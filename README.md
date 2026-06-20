 AI Resume Screening and Skill Matching System

 Project Overview

The AI Resume Screening and Skill Matching System is a web-based application developed using Python and Streamlit. It automates the process of screening resumes by comparing candidate skills with job requirements and ranking candidates based on their suitability.

This system helps recruiters and HR professionals save time by automatically identifying the most suitable candidates for a job role.

Features

* Upload multiple resumes (DOCX/PDF)
* Extract candidate information from resumes
* Extract skills from resumes
* Analyze Job Description (JD)
* Match candidate skills with JD skills
* Calculate candidate match scores
* Rank candidates based on scores
* Store screening results in SQLite database
* Generate Excel screening reports
* Download screening reports
* View screening history

 Technologies Used

* Python
* Streamlit
* Pandas
* SQLite
* OpenPyXL
* Python-Docx
* PDFPlumber

Project Structure

AI_Resume_Screening_System/
│
├── app.py
├── parser.py
├── matcher.py
├── skill_extractor.py
├── database.py
├── excel_report.py
├── requirements.txt
├── resumes.db
│
├── uploads/
├── reports/
├── sample_resumes/
└── README.md



Installation

1. Create Virtual Environment

python -m venv venv

2. Activate Virtual Environment

Windows:

venv\Scripts\activate

3. Install Dependencies

python -m pip install --upgrade pip
python -m pip install streamlit pandas openpyxl python-docx pdfplumber PyPDF2

4. Running the Application

python -m streamlit run app.py

5. Open the browser and navigate to:

http://localhost:8501


 Workflow

1. Enter the Job Description.
2. Upload one or more resumes.
3. Click **Start Screening**.
4. The system extracts candidate skills.
5. Skills are matched against the Job Description.
6. Candidates are scored and ranked.
7. Results are stored in the database.
8. Excel reports can be generated and downloaded.

 Sample Output

* Candidate Rankings
* Match Percentage
* Matched Skills
* Missing Skills
* Excel Report Generation
* Screening History

 Future Enhancements

* AI-based semantic skill matching
* Candidate summary generation using Generative AI
* Interview question generation
* Email notifications
* Cloud deployment
* Recruiter login system

 Benefits

* Reduces manual resume screening effort
* Improves hiring efficiency
* Provides objective candidate ranking
* Generates downloadable reports
* Maintains screening history

 Author

Krithika S

License

This project is developed for educational and academic purposes.