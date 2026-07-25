import re


def extract_email(text):
    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    match = re.search(pattern, text)

    if match:
        return match.group()

    return None


def extract_phone(text):
    pattern = r"(\+91[-\s]?)?[6-9]\d{9}"
    match = re.search(pattern, text)

    if match:
        return match.group()

    return None


def extract_github(text):
    pattern = r"(https?://)?(www\.)?github\.com/[A-Za-z0-9_-]+"
    match = re.search(pattern, text, re.IGNORECASE)

    if match:
        return match.group()

    return None


def extract_name(text):
    lines = text.split("\n")

    for line in lines[:10]:

        line = line.strip()

        if len(line) > 3 and len(line.split()) <= 4:

            if not any(char.isdigit() for char in line):

                return line

    return None


def extract_resume_details(text):

    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "github": extract_github(text)
    }
from backend.services.skills_extractor import extract_skills