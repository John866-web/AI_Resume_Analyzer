import streamlit as st

from resume_parser import parse_resume
from text_cleaner import clean_text
from skill_extractor import extract_skills
from job_matcher import recommend_jobs
from roadmap_generator import generate_roadmap

import tempfile

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer and Job Recommendation System")

st.write(
    "Upload your resume (PDF or DOCX) and discover the best matching job roles."
)

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

if uploaded_file is not None:

    suffix = "." + uploaded_file.name.split(".")[-1]

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
        temp_file.write(uploaded_file.read())
        temp_path = temp_file.name

    resume_text = parse_resume(temp_path)

    cleaned_text = clean_text(resume_text)

    skills = extract_skills(cleaned_text)

    st.subheader("✅ Skills Detected")

    if skills:
        st.write(skills)
    else:
        st.warning("No matching skills found.")

    recommendations = recommend_jobs(skills)

    st.subheader("🎯 Top Job Recommendations")

    for job in recommendations[:3]:

        st.markdown("---")

        st.subheader(
            f"{job['Job Role']} - {job['Match Score']}%"
        )

        st.write("✅ Matched Skills:")
        st.write(job["Matched Skills"])

        st.write("❌ Missing Skills:")
        st.write(job["Missing Skills"])

        roadmap = generate_roadmap(
            job["Missing Skills"]
        )

        st.write("📚 Learning Roadmap:")

        for step in roadmap:
            st.write(step)