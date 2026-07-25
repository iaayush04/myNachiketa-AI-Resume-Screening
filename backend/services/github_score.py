def calculate_github_score(github_data):
    score = 0

    # Repository Score (Max 20)
    repo_count = github_data["public_repositories"]
    score += min(repo_count * 2, 20)

    # Stars Score (Max 20)
    stars = github_data["total_stars"]
    score += min(stars * 2, 20)

    # Languages Score (Max 20)
    language_count = len(github_data["languages"])
    score += min(language_count * 5, 20)

    # AI/ML Project Score (Max 25)
    ai_projects = 0

    keywords = [
        "ai",
        "machine",
        "ml",
        "deep",
        "neural",
        "tensorflow",
        "pytorch"
    ]

    for repo in github_data["repositories"]:
        repo_name = repo["name"].lower()

        if any(keyword in repo_name for keyword in keywords):
            ai_projects += 1

    score += min(ai_projects * 25, 25)

    # Followers Score (Max 15)
    followers = github_data["followers"]
    score += min(followers, 15)

    return {
        "github_score": score,
        "repository_score": min(repo_count * 2, 20),
        "stars_score": min(stars * 2, 20),
        "language_score": min(language_count * 5, 20),
        "ai_project_score": min(ai_projects * 25, 25),
        "followers_score": min(followers, 15)
    }