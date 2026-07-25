import re

SKILLS = [
    "Python",
    "Java",
    "C",
    "C++",
    "SQL",
    "Git",
    "GitHub",
    "FastAPI",
    "Flask",
    "Django",
    "Machine Learning",
    "Deep Learning",
    "TensorFlow",
    "PyTorch",
    "Power BI",
    "Pandas",
    "NumPy",
    "Docker",
    "Linux",
    "AWS",
    "Azure",
]


def extract_required_skills(text: str):
    """
    Job Description se required skills extract karta hai.
    """

    detected = []

    for skill in SKILLS:
        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, text, re.IGNORECASE):
            detected.append(skill)

    return detected