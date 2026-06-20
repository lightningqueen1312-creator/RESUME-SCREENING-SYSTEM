import os
import pdfplumber
from docx import Document


def extract_text(file_path):

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"File does not exist: {file_path}"
        )

    text = ""

    if file_path.lower().endswith(".pdf"):

        with pdfplumber.open(file_path) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

    elif file_path.lower().endswith(".docx"):

        doc = Document(file_path)

        for para in doc.paragraphs:

            if para.text.strip():
                text += para.text.strip() + "\n"

    return text


def extract_candidate_name(text):

    lines = text.splitlines()

    for line in lines:

        cleaned_line = line.strip()

        if cleaned_line:
            return cleaned_line

    return "Unknown Candidate"