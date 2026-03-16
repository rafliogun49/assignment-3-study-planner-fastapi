from pydantic import BaseModel, Field

class StudyDay(BaseModel):
    day: int = Field(description="Day number, starting from 1")
    focus: str = Field(description="Main focus for this day")
    tasks: list[str] = Field(description="Concrete tasks for this day")
    estimated_hours: float = Field(description="Estimated study hours for this day")

class StudyPlan(BaseModel):
    summary: str = Field(description="Short summary of the whole plan")
    daily_plan: list[StudyDay] = Field(description="Day-by-day plan")
    tips: list[str] = Field(description="Tips to stay consistent")