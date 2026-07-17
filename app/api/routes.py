import os
import shutil
from pathlib import Path

from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from app.services.parser_service import parser_service
from app.services.comparision_service import comparison_service
from app.agent.analysis_agent import analysis_agent
from app.agent.verdict_agent import verdict_agent


router = APIRouter()


UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):

    file_path = UPLOAD_DIR / resume.filename

    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(resume.file, buffer)

        # Parse the uploaded resume
        resume_text = parser_service.parse(str(file_path))

        # Single LLM call: Extract resume + JD
        extraction = analysis_agent.analyze(
            resume=resume_text,
            job_description=job_description,
        )

        # Deterministic comparison
        comparison = comparison_service.compare(extraction)

        # Second LLM call: Generate verdict
        verdict = verdict_agent.evaluate(
            resume=extraction.resume,
            job_description=extraction.job_description,
            comparison=comparison,
        )

        return {
            "matching_skills": comparison.matching_skills,
            "missing_skills": comparison.missing_skills,
            "percentage_match": comparison.percentage_match,
            "verdict": verdict.verdict,
            "reasons": verdict.reasons,
    }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:

        if file_path.exists():
            os.remove(file_path)