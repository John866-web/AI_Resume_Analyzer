import pandas as pd


def load_skill_dictionary(csv_path="data/skill_dictionary.csv"):
    """
    Load skills from CSV file.
    """

    df = pd.read_csv(csv_path)

    skills = df["Skill"].dropna().tolist()

    return [skill.lower() for skill in skills]


def extract_skills(cleaned_text):
    """
    Extract matching skills from resume text.
    """

    skill_list = load_skill_dictionary()

    detected_skills = []

    for skill in skill_list:

        if skill.lower() in cleaned_text:
            detected_skills.append(skill.title())

    return sorted(list(set(detected_skills)))