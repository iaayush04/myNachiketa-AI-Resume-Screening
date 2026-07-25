def match_resume_with_jd(
    resume_skills: list[str],
    jd_skills: list[str]
):
    """
    Resume skills aur Job Description skills compare karta hai.
    """

    # Case-insensitive comparison ke liye
    resume_set = {skill.lower() for skill in resume_skills}
    jd_set = {skill.lower() for skill in jd_skills}

    # Common skills
    matched = resume_set.intersection(jd_set)

    # JD me jo skills hain lekin resume me nahi
    missing = jd_set.difference(resume_set)

    # Match Percentage
    if len(jd_set) == 0:
        percentage = 0
    else:
        percentage = round((len(matched) / len(jd_set)) * 100, 2)

    return {
        "matched_skills": sorted(list(matched)),
        "missing_skills": sorted(list(missing)),
        "match_percentage": percentage
    }