from pydantic import BaseModel, Field


class ComparisonSchema(BaseModel):
    """
    Output of Assignment 1 comparison.
    """

    matching_skills: list[str] = Field(
        default_factory=list,
        description="Skills present in both the resume and job description."
    )

    missing_skills: list[str] = Field(
        default_factory=list,
        description="Required skills missing from the resume."
    )

    percentage_match: float = Field(
        default=0.0,
        description="Percentage of required skills matched."
    )