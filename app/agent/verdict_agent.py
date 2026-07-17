from app.prompts.verdict_prompt import VERDICT_PROMPT
from app.schemas.verdict_schema import VerdictSchema
from app.services.llm_service import llm_service


class VerdictAgent:

    def __init__(self):
        self.chain = (
            VERDICT_PROMPT
            | llm_service.get_llm().with_structured_output(VerdictSchema)
        )

    def evaluate(
        self,
        resume,
        job_description,
        comparison,
    ) -> VerdictSchema:

        return self.chain.invoke(
            {
                "resume": resume.model_dump_json(indent=2),
                "job_description": job_description.model_dump_json(indent=2),
                "comparison": comparison.model_dump_json(indent=2),
            }
        )


verdict_agent = VerdictAgent()