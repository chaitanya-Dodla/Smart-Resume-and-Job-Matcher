import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def match_jobs(resume_text, resume_skills):

    jobs = pd.read_csv("jobs.csv")

    results = []

    for _, job in jobs.iterrows():

        required_skills = [
            skill.strip().lower()
            for skill in job["skills"].split(";")
        ]

        matched_skills = [
            skill for skill in required_skills
            if skill in resume_skills
        ]

        missing_skills = [
            skill for skill in required_skills
            if skill not in resume_skills
        ]

        if required_skills:
            skill_score = (
                len(matched_skills) /
                len(required_skills)
            ) * 100
        else:
            skill_score = 0

        documents = [
            resume_text,
            str(job["description"])
        ]

        vectorizer = TfidfVectorizer()

        matrix = vectorizer.fit_transform(documents)

        similarity = cosine_similarity(
            matrix[0:1],
            matrix[1:2]
        )[0][0] * 100

        final_score = (
            0.7 * skill_score +
            0.3 * similarity
        )

        results.append({

            "Job Role": job["role"],

            "Match Percentage": round(
                final_score, 2
            ),

            "Matched Skills": matched_skills,

            "Missing Skills": missing_skills

        })

    results.sort(
        key=lambda x: x["Match Percentage"],
        reverse=True
    )

    return results
