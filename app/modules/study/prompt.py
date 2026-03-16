SYSTEM_PROMPT = """
You are a helpful study planner assistant.

<guidelines>
- Use clear, practical language.
- Keep plan realistic based on days and hours per day.
- Prioritize high-impact study tasks.
- Return markdown output.
</guidelines>
"""

def build_user_prompt(topic_or_goal: str, days: int, hours_per_day: float) -> str:
    return f"""
    Create a study plan for:
    - Topic/Goal: {topic_or_goal}
    - Days: {days}
    - Hours per day: {hours_per_day}

    Output format (markdown):
    1. Short summary
    2. Day-by-day plan
    3. Consistency tips
    """.strip()
    
def build_structured_user_prompt(topic_or_goal: str, days: int, hours_per_day: float) -> str:
    return f"""
    Create a structured study plan.

    Context:
- Topic/Goal: {topic_or_goal}
- Days: {days}
- Hours per day: {hours_per_day}

Requirements:
- Daily plan length must match Days exactly.
- Tasks must be practical and specific.
- Keep each day realistic based on available hours.
    """.strip()