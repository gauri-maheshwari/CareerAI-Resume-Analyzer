
def generate_recommendations(missing_skills, resume_text):

    recommendations = []

    # Recommend missing skills
    if missing_skills:
        recommendations.append(
            "Consider learning these job-relevant skills: "
            + ", ".join(sorted(missing_skills))
        )

    # Check project section
    if "project" not in resume_text.lower():
        recommendations.append(
            "Add a Projects section to showcase practical experience."
        )

    # Check experience section
    if "experience" not in resume_text.lower():
        recommendations.append(
            "Add relevant internship, work, or practical experience."
        )

    # General suggestions
    recommendations.append(
        "Use clear action verbs in your project descriptions."
    )

    recommendations.append(
        "Customize your resume according to the target job description."
    )

    return recommendations
