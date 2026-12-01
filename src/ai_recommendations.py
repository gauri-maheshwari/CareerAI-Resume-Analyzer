
from src.gemini_client import client


def generate_recommendations(
    resume_text,
    job_description,
    matched_skills,
    missing_skills,
    resume_score
):
    """
    Generate personalized AI career recommendations using Gemini.
    """

    prompt = f"""
You are an expert AI career advisor.

Analyze the candidate's resume against the given job description.

RESUME:
{resume_text[:5000]}

JOB DESCRIPTION:
{job_description}

MATCHED SKILLS:
{matched_skills}

MISSING SKILLS:
{missing_skills}

RESUME SIMILARITY SCORE:
{resume_score}%

Provide the following:

1. Resume Analysis:
   Explain how well the resume matches the job description.

2. Three Specific Improvement Suggestions:
   Give practical suggestions to improve the resume.

3. Skills to Learn:
   Identify important missing skills the candidate should learn.

4. Recommended Projects:
   Suggest projects that would strengthen the candidate's resume.

5. Personalized Learning Roadmap:
   Provide a structured roadmap with beginner, intermediate,
   and advanced steps.

Be practical, honest, specific, and encouraging.

Never invent candidate experience, projects, or achievements.
Base your recommendations only on the provided information.
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        if response and response.text:
            return response.text.strip()

        return "Gemini returned an empty response. Please try again."

    except Exception as error:
        print(f"Gemini API Error: {error}")
        return (
            "AI recommendations are temporarily unavailable. "
            "Please check your Gemini API configuration and try again."
        )
