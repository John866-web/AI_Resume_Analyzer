def generate_roadmap(missing_skills):
    """
    Generate a simple learning roadmap based on missing skills.
    """

    roadmap = []

    for index, skill in enumerate(missing_skills, start=1):
        roadmap.append(f"Week {index}: Learn {skill}")

    if not roadmap:
        roadmap.append("Congratulations! Your resume already matches the selected job role.")

    return roadmap