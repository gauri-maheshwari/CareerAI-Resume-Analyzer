
import os
import tempfile

from src.resume_parser import extract_text
from src.skill_extractor import extract_skills
from src.tfidf_vectorizer import (
    create_tfidf_vectors,
    calculate_similarity
)
from src.skill_matcher import match_skills
from src.score_calculator import calculate_resume_score
from src.ai_recommendations import generate_recommendations

def analyze_resume(pdf_file, job_description):

    if not job_description or not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    if not pdf_file:
        raise ValueError("Please upload a resume PDF.")

    temp_path = None

    try:
        # 1. Save uploaded PDF temporarily
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(pdf_file)
            temp_path = temp_file.name

        # 2. Extract resume text
        resume_text = extract_text(temp_path)

        if not resume_text or not resume_text.strip():
            raise ValueError(
                "Could not extract text from the PDF. "
                "Please upload a text-based PDF."
            )

        # 3. Extract skills
        resume_skills = extract_skills(resume_text)
        required_skills = extract_skills(job_description)

        if not required_skills:
            raise ValueError(
                "No recognizable skills found in the job description."
            )

        # 4. Calculate TF-IDF similarity
        vectors, vectorizer = create_tfidf_vectors(
            resume_text,
            job_description
        )

        similarity_score = calculate_similarity(vectors)

        # 5. Match skills
        matched_skills, missing_skills, skill_percentage = match_skills(
            resume_skills,
            required_skills
        )

        # 6. Calculate final score
        resume_score = calculate_resume_score(
            similarity_score,
            skill_percentage
        )

        # 7. Generate AI recommendations
        try:
            recommendations = generate_recommendations(
                resume_text,
                job_description,
                matched_skills,
                missing_skills,
                resume_score
            )
        except Exception as error:
            print(f"Gemini recommendation error: {error}")
            recommendations = (
                "AI recommendations are temporarily unavailable. "
                "Please try again later."
            )

        # 8. Return structured analysis
        return {
            "resume_score": resume_score,
            "similarity_score": round(similarity_score * 100, 2),
            "skill_match_percentage": skill_percentage,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "resume_skills": resume_skills,
            "required_skills": required_skills,
            "recommendations": recommendations
        }

    finally:
        # 9. Remove temporary PDF
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)