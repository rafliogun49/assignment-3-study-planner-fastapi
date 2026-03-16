MODEL_PRICING_PER_1M = {
    "google/gemini-3-flash-preview": {
        "input": 0.50,   # USD per 1M input tokens 
        "output": 3.00,  # USD per 1M output tokens 
    }
}

def extract_usage(response) -> dict:
    usage = getattr(response, "usage", None)
    if not usage:
        return {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
    return {
        "prompt_tokens": int(getattr(usage, "prompt_tokens", 0)), 
        "completion_tokens": int(getattr(usage, "completion_tokens", 0)), 
        "total_tokens": int(getattr(usage, "total_tokens", 0))
        }

def estimate_cost_usd(model: str, prompt_tokens: int, completion_tokens: int) -> float:
    pricing = MODEL_PRICING_PER_1M.get(model, {"input": 0.0, "output": 0.0})
    input_cost = (prompt_tokens / 1_000_000) * pricing["input"]
    output_cost = (completion_tokens / 1_000_000) * pricing["output"]
    return round(input_cost + output_cost, 8)