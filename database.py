import streamlit as st
import pandas as pd
import sqlite3
import os
from io import BytesIO
from datetime import datetime


DATABASE_NAME = "resumes.db"


def create_database():
    """
    Create the candidates table.
    """

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS candidates (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        candidate_name TEXT,
        resume_skills TEXT,
        jd_skills TEXT,
        matched_skills TEXT,
        missing_skills TEXT,
        score REAL,
        job_description TEXT,
        screened_at TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_candidate(
    candidate_name,
    resume_skills,
    jd_skills,
    matched_skills,
    missing_skills,
    score,
    job_description
):
    """
    Insert screening results into database.
    """

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    screened_at = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    cursor.execute("""
    INSERT INTO candidates (
        candidate_name,
        resume_skills,
        jd_skills,
        matched_skills,
        missing_skills,
        score,
        job_description,
        screened_at
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        candidate_name,
        ", ".join(resume_skills),
        ", ".join(jd_skills),
        ", ".join(matched_skills),
        ", ".join(missing_skills),
        score,
        job_description,
        screened_at
    ))

    conn.commit()
    conn.close()


def fetch_all_records():
    """
    Retrieve all screening history.
    """

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id,
        candidate_name,
        resume_skills,
        jd_skills,
        matched_skills,
        missing_skills,
        score,
        screened_at
    FROM candidates
    ORDER BY id DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return records


def fetch_records_for_excel():
    """
    Retrieve all fields required
    for Excel export.
    """

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        candidate_name,
        resume_skills,
        jd_skills,
        matched_skills,
        missing_skills,
        score,
        job_description,
        screened_at
    FROM candidates
    ORDER BY id DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return records
 # -----------------------------------
# Screening History Viewer
# -----------------------------------

st.header("📂 Screening History")

history_records = fetch_all_records()

if history_records:

    history_data = []

    for record in history_records:

        history_data.append({
            "Candidate": record[0],
            "Score": record[5],
            "Screened At": record[7]
        })

    history_df = pd.DataFrame(history_data)

    st.dataframe(
        history_df,
        use_container_width=True
    )

else:

    st.info("No screening history available.")
