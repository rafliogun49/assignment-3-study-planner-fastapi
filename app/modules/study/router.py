from app.modules.study.schemas import StudyPlan
from app.utils.openai import client, DEFAULT_MODEL
from app.modules.study.prompt import build_user_prompt, SYSTEM_PROMPT, build_structured_user_prompt
from fastapi import APIRouter, Form, Request
from fastapi.templating import Jinja2Templates
import markdown
import time
from app.utils.observability import estimate_cost_usd, extract_usage


study_router = APIRouter(prefix="/study", tags=["study"])
templates = Jinja2Templates(directory="templates")

@study_router.get("/")
def get_study_form(request: Request):
    return templates.TemplateResponse("study_form.html", {"request": request})

@study_router.post("/")
def post_study_form(
    request: Request, 
    topic_or_goal: str = Form(...), 
    days: int = Form(...), 
    hours_per_day: float = Form(...), 
    output_mode: str = Form(...)
    ):
    structured_plan = None
    result_html = ""
    error_message = None
    res = None
    start = time.perf_counter()

    try:
        if output_mode == "text":
            user_prompt = build_user_prompt(topic_or_goal, days, hours_per_day)

            res = client.chat.completions.create(
                model = DEFAULT_MODEL,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
                extra_body={"reasoning": {"enabled": True}}
            )

            content = res.choices[0].message.content or "No content returned."
            result_html = markdown.markdown(content)
        elif output_mode == "structured":
            user_prompt = build_structured_user_prompt(topic_or_goal, days, hours_per_day)
            res = client.chat.completions.parse(
                model=DEFAULT_MODEL,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt}
                ],
                extra_body={"reasoning": {"enabled": True}},
                response_format=StudyPlan
            )
            parsed = res.choices[0].message.parsed
            structured_plan = parsed.model_dump() if parsed else None
        else:
            error_message = "Invalid output_mode"

    except Exception as exc:
        error_message = str(exc)
    
    latency_ms = round((time.perf_counter() - start) * 1000, 2)
    usage = extract_usage(res) if res else {
        "prompt_tokens": 0,
        "completion_tokens": 0,
        "total_tokens": 0,
    }

    estimated_cost_usd = estimate_cost_usd(
    DEFAULT_MODEL, usage["prompt_tokens"], usage["completion_tokens"]
)


    meta = {
        "model": DEFAULT_MODEL,
        "latency_ms": latency_ms,
        "prompt_tokens": usage["prompt_tokens"],
        "completion_tokens": usage["completion_tokens"],
        "total_tokens": usage["total_tokens"],
        "estimated_cost_usd": estimated_cost_usd
    }
    print(f"[study-observability] {meta}")
    
    return templates.TemplateResponse(
        "study_result.html",
        {
           "request": request,
            "topic_or_goal": topic_or_goal,
            "days": days,
            "hours_per_day": hours_per_day,
            "output_mode": output_mode,
            "result_html": result_html,
            "structured_plan": structured_plan,
            "error_message": error_message,
            "meta": meta  
        }    
    )