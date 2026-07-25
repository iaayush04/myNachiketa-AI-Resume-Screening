import requests


def analyze_github(username: str):
    """
    Analyze a GitHub profile and repositories.
    """

    user_url = f"https://api.github.com/users/{username}"
    repos_url = f"https://api.github.com/users/{username}/repos"

    # User Details
    user_response = requests.get(user_url)

    if user_response.status_code != 200:
        return None

    user = user_response.json()

    # Repository Details
    repos_response = requests.get(repos_url)
    repos = repos_response.json()

    total_stars = 0
    languages = set()

    repo_details = []

    for repo in repos:

        total_stars += repo["stargazers_count"]

        if repo["language"]:
            languages.add(repo["language"])

        repo_details.append({
            "name": repo["name"],
            "language": repo["language"],
            "stars": repo["stargazers_count"],
            "forks": repo["forks_count"]
        })

    return {
        "username": user["login"],
        "public_repositories": user["public_repos"],
        "followers": user["followers"],
        "following": user["following"],
        "total_stars": total_stars,
        "languages": list(languages),
        "repositories": repo_details
    }