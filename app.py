
import streamlit as st
from pypdf import PdfReader
from io import BytesIO

st.title("Resume Screening & Job Matching System")
st.write("Upload your resume and compare it with a job description.")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_description = st.text_area("Enter Job Description")

skills = [
    "Python", "SQL", "Java", "Machine Learning",
    "Data Science", "Excel", "Communication",
    "AWS", "Generative AI"
]

if st.button("Analyze Resume"):
    if uploaded_file is not None and job_description.strip():

        reader = PdfReader(BytesIO(uploaded_file.getvalue()))
        resume_text = ""

        for page in reader.pages:
            resume_text += page.extract_text() or ""

        found_skills = [
            skill for skill in skills
            if skill.lower() in resume_text.lower()
        ]

        job_skills = [
            skill for skill in skills
            if skill.lower() in job_description.lower()
        ]

        matched_skills = [
            skill for skill in job_skills
            if skill.lower() in [s.lower() for s in found_skills]
        ]

        missing_skills = [
            skill for skill in job_skills
            if skill.lower() not in [s.lower() for s in found_skills]
        ]

        score = len(matched_skills) / len(job_skills) * 100 if job_skills else 0

        st.subheader("Resume Screening Report")
        st.write("Identified Skills:", found_skills)
        st.write("Matched Skills:", matched_skills)
        st.write("Missing Skills:", missing_skills)
        st.metric("Resume Matching Score", f"{score:.1f}%")

        if score >= 80:
            st.success("Excellent Match!")
        elif score >= 50:
            st.warning("Moderate Match. Some improvement needed.")
        else:
            st.error("Low Match. Skill development recommended.")

    else:
        st.error("Please upload a resume and enter a job description.")
