from pydantic import BaseModel, Field

class Experience(BaseModel):
    company: str = Field(description = "Company name")
    role: str = Field(description = "Job Title")
    duration: str = Field(description = "Employment Duration")

class Project(BaseModel):
    name: str 
    description: str
    technologies: list[str]

class ResumeSchema(BaseModel):
    name: str
    email: str
    phone: str
    skills: list[str]
    education: list[str]
    certifications: list[str]
    experience: list[Experience]
    projects: list[Project]
    summary: str