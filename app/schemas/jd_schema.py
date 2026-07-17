from pydantic import BaseModel, Field

class JobDescriptionSchema(BaseModel):
    job_title: str = Field(
        default="",
        description="Title of the job position."
    )

    company: str = Field(
        default="",
        description="Company name if mentioned."
    )

    required_skills: list[str] = Field(
        default_factory=list,
        description="Mandatory technical skills."
    )

    preferred_skills: list[str] = Field(
        default_factory=list,
        description="Optional or preferred skills."
        )

    responsibilities: list[str] = Field(
        default_factory=list,
        description="Primary responsibilities."
        )

    qualifications: list[str] = Field(
        default_factory=list,
        description="Educational or certification requirements."
        )

    experience_required: str = Field(
        default="",
        description="Years of experience required."
        )

    summary: str = Field(
        default="",
        description="Brief summary of the role."
    )