import pandas as pd


def recommend_jobs(detected_skills, csv_path="data/job_roles.csv"):
    """
    Recommend job roles based on detected skills.
    """

    jobs = pd.read_csv(csv_path)

    recommendations = []

    for _, row in jobs.iterrows():

        role = row["Job_Role"]

        required_skills = [
            skill.strip().lower()
            for skill in row["Required_Skills"].split(",")
        ]

        matched = []

        missing = []

        for skill in required_skills:

            if skill in [s.lower() for s in detected_skills]:
                matched.append(skill.title())
            else:
                missing.append(skill.title())

        score = round((len(matched) / len(required_skills)) * 100, 2)

        recommendations.append({
            "Job Role": role,
            "Match Score": score,
            "Matched Skills": matched,
            "Missing Skills": missing
        })

    recommendations = sorted(
        recommendations,
        key=lambda x: x["Match Score"],
        reverse=True
    )

    return recommendations