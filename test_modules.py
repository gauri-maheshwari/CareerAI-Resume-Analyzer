
from src.skill_extractor import extract_skills
from src.skill_matcher import match_skills
from src.score_calculator import calculate_resume_score

# Sample resume
resume_text = """
Experienced Python and Java developer.
Knowledge of SQL, Machine Learning, Git and FastAPI.
"""

# Sample job description
job_description = """
Looking for a developer skilled in Python, Java,
Machine Learning, FastAPI, Docker and AWS.
"""

# 1. Extract skills
resume_skills = extract_skills(resume_text)
required_skills = extract_skills(job_description)

# 2. Match skills
matched, missing, skill_percentage = match_skills(
    resume_skills, required_skills
)

# 3. Calculate similarity (sample value for testing)
similarity_score = 0.75

final_score = calculate_resume_score(
    similarity_score, skill_percentage
)

print("Resume Skills:", resume_skills)
print("Required Skills:", required_skills)
print("Matched Skills:", matched)
print("Missing Skills:", missing)
print("Skill Match:", skill_percentage, "%")
print("Final Score:", final_score, "%")
