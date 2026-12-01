
def normalize_skill(skill):
    aliases = {
        "ml": "machine learning",
        "ai": "artificial intelligence",
        "js": "javascript",
        "ts": "typescript",
        "sklearn": "scikit-learn",
        "powerbi": "power bi",
        "postgres": "postgresql",
        "nodejs": "node.js"
    }

    skill = skill.strip().lower()
    return aliases.get(skill, skill)


def match_skills(resume_skills, required_skills):

    resume_set = {
        normalize_skill(skill) for skill in resume_skills
    }

    required_set = {
        normalize_skill(skill) for skill in required_skills
    }

    matched_skills = sorted(resume_set & required_set)
    missing_skills = sorted(required_set - resume_set)

    if not required_set:
        match_percentage = 0.0
    else:
        match_percentage = (
            len(matched_skills) / len(required_set)
        ) * 100

    return matched_skills, missing_skills, round(match_percentage, 2)
