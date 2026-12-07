
import re
import fitz


KNOWN_SKILLS = [
    "python", "sql", "excel", "power bi",
    "tableau", "machine learning", "pandas",
    "numpy", "flask", "java", "c++",
    "statistics", "data analysis",
    "data visualization", "html", "css",
    "javascript", "mysql", "mongodb",
    "git", "aws", "azure", "pyspark",
    "etl", "deep learning", "nlp",
    "tensorflow", "pytorch", "rest api"
]


def extract_pdf_text(path):

    with fitz.open(path) as document:

        text = ""

        for page in document:
            text += page.get_text("text") + "\n"

    return text


def extract_skills(text):

    text = (text or "").lower()

    found = []

    for skill in KNOWN_SKILLS:

        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(skill)
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, text):
            found.append(skill)

    return sorted(set(found))


def estimate_resume_sections(text):

    text = (text or "").lower()

    sections = {
        "Education": ["education", "academic"],
        "Experience": ["experience", "internship"],
        "Projects": ["projects", "project"],
        "Skills": ["skills", "technical skills"],
        "Certifications": ["certification", "certificates"]
    }

    result = {}

    for section, keywords in sections.items():

        result[section] = any(
            keyword in text for keyword in keywords
        )

    return result
