import fitz


def extract_resume_text(filepath):

    if not filepath:
        return ""

    text = ""

    doc = fitz.open(filepath)

    for page in doc:
        text += page.get_text()

    doc.close()

    return text