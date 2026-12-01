
import re

SKILL_CATEGORIES = {
    "programming": [
        "python", "java", "javascript", "typescript", "c", "c++", "c#",
        "php", "ruby", "go", "rust", "kotlin", "swift"
    ],
    "web_development": [
        "html", "css", "react", "angular", "vue", "node.js",
        "express.js", "next.js", "tailwind css", "bootstrap",
        "rest api", "rest apis", "graphql"
    ],
    "ai_ml_data": [
        "machine learning", "deep learning", "artificial intelligence",
        "natural language processing", "nlp", "computer vision",
        "tensorflow", "pytorch", "scikit-learn", "keras",
        "pandas", "numpy", "matplotlib", "seaborn",
        "data analysis", "data science", "statistics",
        "power bi", "tableau", "excel", "sql", "mongodb"
    ],
    "backend_cloud": [
        "fastapi", "flask", "django", "spring boot",
        "microservices", "docker", "kubernetes", "aws",
        "azure", "google cloud", "firebase", "git",
        "github", "postgresql", "mysql", "redis"
    ],
    "business_management": [
        "project management", "business analysis",
        "business development", "strategic planning",
        "leadership", "team management", "crm",
        "stakeholder management", "problem solving",
        "communication", "negotiation"
    ],
    "marketing": [
        "digital marketing", "seo", "sem",
        "content marketing", "email marketing",
        "social media marketing", "google analytics",
        "market research", "brand management",
        "advertising", "copywriting"
    ],
    "finance_accounting": [
        "financial analysis", "financial modeling",
        "accounting", "bookkeeping", "budgeting",
        "forecasting", "auditing", "taxation",
        "risk management", "financial reporting"
    ],
    "hr_operations": [
        "human resources", "recruitment", "talent acquisition",
        "payroll", "employee engagement", "hr analytics",
        "operations management", "supply chain management",
        "inventory management"
    ],
    "design": [
        "ui/ux", "user interface design", "user experience design",
        "figma", "adobe photoshop", "adobe illustrator",
        "wireframing", "prototyping", "graphic design",
        "visual design"
    ]
}

ALIASES = {
    "sklearn": "scikit-learn",
    "ml": "machine learning",
    "ai": "artificial intelligence",
    "js": "javascript",
    "ts": "typescript",
    "powerbi": "power bi",
    "postgres": "postgresql",
    "nodejs": "node.js"
}


def extract_skills(text):
    if not text:
        return []

    text = text.lower()
    found_skills = set()

    for category_skills in SKILL_CATEGORIES.values():
        for skill in category_skills:
            pattern = (
                r"(?<![a-z0-9])"
                + re.escape(skill.lower())
                + r"(?![a-z0-9])"
            )

            if re.search(pattern, text):
                found_skills.add(skill.lower())

    for alias, canonical in ALIASES.items():
        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(alias)
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, text):
            found_skills.add(canonical)

    return sorted(found_skills)
