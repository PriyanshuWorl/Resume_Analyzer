from pydantic import BaseModel

from app.schemas.resume_schema import ResumeSchema
from app.schemas.jd_schema import JobDescriptionSchema


class AnalysisSchema(BaseModel):
    resume: ResumeSchema

    job_description: JobDescriptionSchema