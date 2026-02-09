from pydantic import BaseModel, Field


class AnalyzeRequest(BaseModel):
    job_description: str = Field(
        ...,
        min_length=10,
        description="Full job description text"
    )


class AnalyzeResponse(BaseModel):
    cover_letter: str
    recruiter_email: str
    skill_gaps: str
    retrieved_sections: list[str]
