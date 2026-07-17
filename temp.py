from app.agent.analysis_agent import analysis_agent
from app.services.comparision_service import comparison_service
from app.services.parser_service import parser_service
from app.agent.verdict_agent import verdict_agent

resume_text = parser_service.parse("app//uploads//Resume.pdf")

job_description = """
We are looking for a Backend Engineer.

Required Skills:
- Python
- FastAPI
- PostgreSQL
- Docker
- Redis

Preferred Skills:
- AWS
- Kubernetes
"""


analysis = analysis_agent.analyze(
    resume=resume_text,
    job_description=job_description,
)

comparison = comparison_service.compare(analysis)

verdict = verdict_agent.evaluate(
    analysis.resume,
    analysis.job_description,
    comparison,
)

print(verdict.model_dump())