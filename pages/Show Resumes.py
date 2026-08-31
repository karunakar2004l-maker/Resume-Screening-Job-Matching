import base64
from pathlib import Path

import mysql.connector
import streamlit as st

from config import get_db_config, get_resume_preview_dir

st.set_page_config(page_title="Shortlisted Resumes", page_icon="📄")

mydb = mysql.connector.connect(**get_db_config())
cur = mydb.cursor()

try:
    cur.execute("SELECT POSITION FROM HR")
    hr_rows = cur.fetchall()
    if not hr_rows:
        st.warning("No hiring requirement has been set yet.")
        st.stop()
    category = hr_rows[0][0].lower()
except Exception as exc:
    st.error(f"Unable to read hiring requirements: {exc}")
    st.stop()

query = "SELECT NAME, EMAIL, LOCATION, SCORE, RESUME, CATEGORY FROM EMPLOYEES WHERE CATEGORY = %s ORDER BY SCORE DESC"
cur.execute(query, (category.upper(),))
resumes = cur.fetchall()

st.title("Shortlisted Resumes")

if not resumes:
    st.info("No shortlisted resumes are currently available for this requirement.")
    st.stop()

cols = st.columns((1, 2, 3, 1))
headers = ["Name", "Email", "Location", "Resume"]
for col, header in zip(cols, headers):
    col.write(header)

preview_dir = get_resume_preview_dir()

for index, row in enumerate(resumes):
    col1, col2, col3, col4 = st.columns((1, 2, 2, 1))
    col1.write(row[0])
    col2.write(row[1])
    col3.write(row[2])

    button_placeholder = col4.empty()
    if button_placeholder.button("View", key=f"view_{index}", type="primary"):
        file_path = preview_dir / f"{row[0]}_{index}.pdf"
        file_path.write_bytes(row[4])

        with open(file_path, "rb") as resume_file:
            base64_pdf = base64.b64encode(resume_file.read()).decode("utf-8")

        pdf_display = (
            f'<iframe src="data:application/pdf;base64,{base64_pdf}" '
            'width="800" height="1200" type="application/pdf"></iframe>'
        )
        st.markdown(pdf_display, unsafe_allow_html=True)
