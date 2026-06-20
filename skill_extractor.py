# skill_extractor.py

SKILLS = [
    "python",
    "java",
    "sql",
    "mysql",
    "postgresql",
    "docker",
    "aws",
    "react",
    "javascript",
    "html",
    "css",
    "git",
    "linux",
    "fastapi",
    "flask",
    "django",
    "machine learning",
    "deep learning",
    "tensorflow",
    "pytorch",
    "data analysis",
    "pandas",
    "numpy",
    "excel",
    "power bi",
    "tableau",
    "mongodb"
]


def extract_skills(text):
    """
    Extract matching skills from text.
    """
    text = text.lower()

    extracted = []

    for skill in SKILLS:
        if skill in text:
            extracted.append(skill)

    return sorted(list(set(extracted)))
