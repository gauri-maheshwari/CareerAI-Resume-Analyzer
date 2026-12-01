
def calculate_resume_score(similarity_score, skill_percentage):

    # Validate inputs
    similarity_score = max(0.0, min(float(similarity_score), 1.0))
    skill_percentage = max(0.0, min(float(skill_percentage), 100.0))

    # Convert similarity score into percentage
    similarity_percentage = similarity_score * 100

    # Weighted job match score
    final_score = (
        0.5 * similarity_percentage +
        0.5 * skill_percentage
    )

    return round(final_score, 2)
