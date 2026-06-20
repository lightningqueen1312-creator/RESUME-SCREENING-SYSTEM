from excel_report import generate_excel_report
import streamlit as st
import pandas as pd
import sqlite3
import os
from io import BytesIO
from datetime import datetime

from parser import (
    extract_text,
    extract_candidate_name
)

from skill_extractor import extract_skills
from matcher import match_skills

from database import (
    create_database,
    insert_candidate,
    fetch_all_records,
    fetch_records_for_excel
)

# -----------------------------
# Streamlit Page Configuration
# -----------------------------

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

# -----------------------------
# Create Required Folders
# -----------------------------

os.makedirs("uploads", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# -----------------------------
# Initialize Database
# -----------------------------

create_database()

# -----------------------------
# Title
# -----------------------------

st.title("📄 AI Resume Screening and Skill Matching System")

st.markdown(
    """
    Upload resumes and compare them with the Job Description
    to identify the best candidates.
    """
)

# -----------------------------
# Job Description Section
# -----------------------------

st.header("Job Description")

job_description = st.text_area(
    "Paste the Job Description",
    height=200
)

# -----------------------------
# Resume Upload Section
# -----------------------------

st.header("Upload Resumes")

uploaded_files = st.file_uploader(
    "Upload PDF or DOCX resumes",
    type=["pdf", "docx"],
    accept_multiple_files=True
)

# -----------------------------
# Start Screening Button
# -----------------------------

screen_button = st.button("Start Screening")
if screen_button:

    if not job_description:
        st.warning("Please enter a Job Description.")

    elif not uploaded_files:
        st.warning("Please upload at least one resume.")

    else:

     st.success("Screening Started...")

    # Extract Job Description Skills
    jd_skills = extract_skills(job_description)

    st.subheader("Job Description Skills")

    st.write(jd_skills)

    results = []

    for uploaded_file in uploaded_files:

        # Save uploaded file
        save_path = os.path.join(
            "uploads",
            uploaded_file.name
        )

        with open(save_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        # Extract resume text
        resume_text = extract_text(save_path)

        # Candidate name
        candidate_name = extract_candidate_name(
            resume_text
        )

        # Candidate skills
        candidate_skills = extract_skills(
            resume_text
        )

        # Match skills
        matched_skills, missing_skills, score = (
            match_skills(
                candidate_skills,
                jd_skills
            )
        )

        # Save into database
        insert_candidate(
            candidate_name,
            candidate_skills,
            jd_skills,
            matched_skills,
            missing_skills,
            score,
            job_description
        )

        # Store results for display
        results.append({
            "Candidate": candidate_name,
            "Resume Skills": ", ".join(candidate_skills),
            "Matched Skills": ", ".join(matched_skills),
            "Missing Skills": ", ".join(missing_skills),
            "Score (%)": score
        })
             
    if results:

        st.subheader("Candidate Rankings")

        df = pd.DataFrame(results)

        df = df.sort_values(
            by="Score (%)",
            ascending=False
        )

        st.dataframe(
            df,
            use_container_width=True
        )
        st.subheader("Download Screening Report")

if st.button("Generate Excel Report"):

    report_path = generate_excel_report()

    if report_path:

        st.success(
            f"Report saved successfully:\n{report_path}"
        )

        with open(report_path, "rb") as file:

            st.download_button(
                label="Download Excel Report",
                data=file,
                file_name=report_path.split("\\")[-1],
                mime=(
                    "application/vnd.openxmlformats-"
                    "officedocument.spreadsheetml.sheet"
                )
            )

    else:
        st.warning(
            "No screening records available."
        )
        import os

    os.makedirs("uploads", exist_ok=True)
    os.makedirs("reports", exist_ok=True)