import os
from datetime import datetime
from openpyxl import Workbook

from database import fetch_records_for_excel


def generate_excel_report():
    """
    Generate an ATS screening report
    and save it in the reports folder.
    """

    records = fetch_records_for_excel()

    if not records:
        return None

    workbook = Workbook()

    sheet = workbook.active
    sheet.title = "Screening Results"

    headers = [
        "Candidate",
        "Resume Skills",
        "JD Skills",
        "Matched Skills",
        "Missing Skills",
        "Score",
        "Job Description",
        "Screened At"
    ]

    sheet.append(headers)

    for row in records:
        sheet.append(list(row))

    timestamp = datetime.now().strftime(
        "%Y-%m-%d_%H-%M-%S"
    )

    filename = (
        f"Screening_Report_{timestamp}.xlsx"
    )

    filepath = os.path.join(
        "reports",
        filename
    )

    workbook.save(filepath)

    return filepath