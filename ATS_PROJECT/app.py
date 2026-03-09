import streamlit as st
from resume_parser import extract_text_from_pdf
from similarity import calculate_similarity
from skill_extractor import extract_skills

st.title("AI Based Resume Screening System (ATS Simulator)")

job_description = st.text_area("Paste Job Description")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")

if uploaded_file is not None and job_description:

    resume_text = extract_text_from_pdf(uploaded_file)
    

    score = calculate_similarity(resume_text, job_description)

    resume_text = extract_text_from_pdf(uploaded_file)

    score = calculate_similarity(resume_text, job_description)

    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)

    matched_skills = []
    missing_skills = []

    for skill in jd_skills:
        if skill in resume_skills:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    st.subheader("ATS Resume Score")
    st.write(f"{score}%")

    st.subheader("Matched Skills")
    st.write(matched_skills)

    st.subheader("Missing Skills")
    st.write(missing_skills)

    if score < 60:
        st.warning("Your resume needs improvement for this job.")

    elif score < 80:
        st.info("Your resume is moderately matching the job.")

    else:
        st.success("Great! Your resume strongly matches the job.")
        