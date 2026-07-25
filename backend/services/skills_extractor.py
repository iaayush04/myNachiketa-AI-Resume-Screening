# backend/services/skills_extractor.py

SKILLS_DB = [
    "Python",
    "Java",
    "C",
    "C++",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "FastAPI",
    "Flask",
    "Django",
    "Git",
    "GitHub",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "TensorFlow",
    "PyTorch",
    "Scikit-learn",
    "Pandas",
    "NumPy",
    "Power BI",
    "Excel",
    "Docker",
    "Kubernetes",
    "Linux",
    "AWS"
]


def extract_skills(text: str):
    text_lower = text.lower()

    found_skills = []

    for skill in SKILLS_DB:
        if skill.lower() in text_lower:
            found_skills.append(skill)

    return sorted(list(set(found_skills)))