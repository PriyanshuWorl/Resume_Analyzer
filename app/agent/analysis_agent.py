from app.prompts.analysis_prompt import ANALYSIS_PROMPT
from app.schemas.analysis_schema import AnalysisSchema
from app.services.llm_service import llm_service


class AnalysisAgent:
    def __init__(self):
        self.chain = (
            ANALYSIS_PROMPT
            | llm_service.get_llm().with_structured_output(AnalysisSchema)
        )

    def analyze(
        self,
        resume: str,
        job_description: str,
    ) -> AnalysisSchema:

        return self.chain.invoke(
            {
                "resume": resume,
                "job_description": job_description,
            }
        )


analysis_agent = AnalysisAgent()