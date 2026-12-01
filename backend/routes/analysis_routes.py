
from fastapi import APIRouter, UploadFile, File, Form, HTTPException

from backend.services.analysis_service import analyze_resume

router = APIRouter()


@router.post("/analyze")
async def analyze_resume_endpoint(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):

    # Validate uploaded file type
    if resume.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF resumes are supported."
        )

    try:
        # Read uploaded PDF
        pdf_file = await resume.read()

        if not pdf_file:
            raise HTTPException(
                status_code=400,
                detail="Uploaded PDF is empty."
            )

        if len(pdf_file) > 10 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="File size must not exceed 10 MB."
            )

        # Run resume analysis
        result = analyze_resume(
            pdf_file,
            job_description
        )

        return {
            "success": True,
            "message": "Resume analyzed successfully.",
            "data": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except HTTPException:
        raise

    except Exception as error:
        print(f"Analysis API error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Something went wrong while analyzing the resume."
        )

    finally:
        await resume.close()
