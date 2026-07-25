def calculate_final_score(resume_score, github_score):
    final_score = (resume_score * 0.6) + (github_score * 0.4)
    return round(final_score, 2)