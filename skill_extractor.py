
import re

SKILLS = [
    "python",
    "java",
    "c",
    "c++",
    "sql",
    "html",
    "css",
    "javascript",
    "machine learning",
    "deep learning",
    "data science",
    "pandas",
    "numpy",
    "aws",
    "excel",
    "mongodb",
    "mysql",
    "power bi",
]


def extract_skills(resume_text):

    text = resume_text.lower()

    found_skills = []

    for skill in SKILLS:

        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(skill)
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills
