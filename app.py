
# ==========================================
# AI RESUME ANALYZER
# Main Application
# ==========================================

# Import required modules
from src.resume_parser import extract_text
from src.skill_extractor import extract_skills
from src.tfidf_vectorizer import (
    create_tfidf_vectors,
    calculate_similarity
)
from src.skill_matcher import match_skills
from src.score_calculator import calculate_resume_score
from src.ai_recommendations import generate_recommendations


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

print("\n======================================")
print("       AI RESUME ANALYZER")
print("======================================")

resume_path = "sample_resume.pdf"

# Sample job description
# Later, users will enter their own job description.

job_description = """
We are looking for a Python Developer.

Required skills include Python, Java, SQL,
Machine Learning, Deep Learning, AWS,
FastAPI, Git and REST APIs.

The candidate should understand data structures,
object oriented programming and database systems.
"""


# ==========================================
# 2. EXTRACT RESUME TEXT
# ==========================================

print("\n[1] Extracting Resume Text...")

resume_text = extract_text(resume_path)

if not resume_text or not resume_text.strip():
    raise ValueError("Could not extract text from resume.")

print("Resume extracted successfully!")


# ==========================================
# 3. EXTRACT RESUME SKILLS
# ==========================================

print("\n[2] Extracting Skills...")

detected_skills = extract_skills(resume_text)

print("Detected Skills:", detected_skills)


# ==========================================
# 4. TF-IDF VECTORIZATION
# ==========================================

print("\n[3] Performing TF-IDF Vectorization...")

vectors, vectorizer = create_tfidf_vectors(
    resume_text,
    job_description
)

print("Vector Shape:", vectors.shape)


# ==========================================
# 5. COSINE SIMILARITY
# ==========================================

print("\n[4] Calculating Text Similarity...")

similarity_score = calculate_similarity(vectors)

similarity_percentage = similarity_score * 100

print(
    "Resume Similarity:",
    round(similarity_percentage, 2),
    "%"
)


# ==========================================
# 6. SKILL MATCHING
# ==========================================

print("\n[5] Matching Resume Skills...")

required_skills = [
    "python",
    "java",
    "sql",
    "machine learning",
    "deep learning",
    "aws",
    "fastapi",
    "git",
    "rest apis"
]

matched_skills, missing_skills, skill_percentage = match_skills(
    detected_skills,
    required_skills
)


# ==========================================
# 7. FINAL RESUME SCORE
# ==========================================

print("\n[6] Calculating Final Resume Score...")

final_score = calculate_resume_score(
    similarity_score,
    skill_percentage
)


# ==========================================
# 8. GENERATE ANALYSIS REPORT
# ==========================================

print("\n")
print("=" * 45)
print("           RESUME ANALYSIS REPORT")
print("=" * 45)

print("\nMATCHED SKILLS:")

if matched_skills:
    for skill in sorted(matched_skills):
        print("  +", skill)
else:
    print("  No matching skills found.")


print("\nMISSING SKILLS:")

if missing_skills:
    for skill in sorted(missing_skills):
        print("  -", skill)
else:
    print("  No missing skills!")


print("\nSCORE BREAKDOWN:")

print(
    "Text Similarity:",
    round(similarity_percentage, 2), "%"
)

print(
    "Skill Match:",
    round(skill_percentage, 2), "%"
)

print(
    "Overall Resume Match:",
    final_score, "%"
)


print("\n" + "=" * 45)
print("       ANALYSIS COMPLETED SUCCESSFULLY")
print("=" * 45)
print("\n[7] Generating AI Recommendations...")

recommendations = generate_recommendations(
    resume_text,
    job_description,
    matched_skills,
    missing_skills,
    similarity_percentage
)

print("\n========== AI CAREER RECOMMENDATIONS ==========")
print(recommendations)