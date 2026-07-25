import os
import requests

DOWNLOAD_FOLDER = "uploads/resumes"

os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)


def download_resume(url: str):

    if not url:
        return None

    filename = url.split("/")[-1]

    filepath = os.path.join(DOWNLOAD_FOLDER, filename)

    response = requests.get(url, timeout=20)

    if response.status_code == 200:

        with open(filepath, "wb") as f:
            f.write(response.content)

        return filepath

    return None