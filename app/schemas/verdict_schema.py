from pydantic import BaseModel, Field


class VerdictSchema(BaseModel):
    """
    Output of Assignment 2.
    """

    verdict: str = Field(
        description="Qualified, Almost There, or Not Yet."
    )

    reasons: list[str] = Field(
        default_factory=list,
        description="Exactly three concise reasons supporting the verdict."
    )