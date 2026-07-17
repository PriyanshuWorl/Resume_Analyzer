from langchain_core.prompts import ChatPromptTemplate

resume_extraction_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert resume parser.
Extract all the relevant infromation from the resume.

Rules:
- Do not invent information.
- Return empty lists if information is missing.
- Preserve technology names exactly.
- Extract every technical skill.
- Extract every project.
- Extract every work experience.
- Return structured information only.
"""),
        ("human",
        """
Resume

{resume}
"""
        )
    ]
)

jd_extraction_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """ 
You are an expert technical recruiter.

The input may be:
- A paragraph
- A job posting
- A company careers page
- A bulleted list
- A mixture of all of the above

Your task is to extract structured information from the text.

Rules:
- Do not invent information.
- Separate required skills from preferred skills.
- If a skill is mentioned as "preferred", "nice to have", "bonus", or "plus", place it in preferred_skills.
- If the requirement is ambiguous, place it in required_skills.
- Return empty fields if information is unavailable.
"""
        ),
        ("human",
         """
Job Description:
{job_description}
"""),
    ]
)