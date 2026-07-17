from app.schemas.analysis_schema import AnalysisSchema
from app.schemas.comparision_schema import ComparisonSchema


class ComparisonService:
    """
    Compares the extracted resume information with the extracted
    job description information to generate the Assignment 1 output.
    """

    @staticmethod
    def compare(analysis: AnalysisSchema) -> ComparisonSchema:

        resume = analysis.resume
        job_description = analysis.job_description

        # Preserve original skill names while comparing case-insensitively
        resume_lookup = {
            skill.strip().lower(): skill.strip()
            for skill in resume.skills
        }

        required_lookup = {
            skill.strip().lower(): skill.strip()
            for skill in job_description.required_skills
        }

        matching = [
            original
            for key, original in required_lookup.items()
            if key in resume_lookup
        ]

        missing = [
            original
            for key, original in required_lookup.items()
            if key not in resume_lookup
        ]

        total_required = len(required_lookup)

        percentage = (
            (len(matching) / total_required) * 100
            if total_required > 0
            else 0.0
        )

        return ComparisonSchema(
            matching_skills=matching,
            missing_skills=missing,
            percentage_match=round(percentage, 2),
        )


comparison_service = ComparisonService()