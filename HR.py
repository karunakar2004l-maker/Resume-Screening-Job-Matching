import streamlit as st
import mysql.connector

from config import get_db_config

st.set_page_config(page_title="HR Dashboard", page_icon="📄")
st.title("Recruitment Requirements")

with st.form("HR form"):
    position = st.text_input(
        label="Position",
        placeholder="Enter the role you are hiring for",
    )
    exp = st.text_input(
        label="Minimum Experience (in years)",
        placeholder="Enter the minimum years of experience",
    )
    submitted = st.form_submit_button("Save requirement")

mydb = mysql.connector.connect(**get_db_config())
cur = mydb.cursor()

if submitted:
    try:
        position_value = position.strip().lower()
        exp_value = int(exp)

        cur.execute("TRUNCATE TABLE HR")
        mydb.commit()

        query = "INSERT INTO HR (Position, Experience) VALUES (%s, %s)"
        cur.execute(query, (position_value, exp_value))
        mydb.commit()
        st.success("Hiring requirement saved successfully.")
    except ValueError:
        st.error("Please enter a valid number for minimum experience.")
    except Exception as exc:
        st.error(f"Database error: {exc}")

show = st.button("Show shortlisted resumes")

if show:
    query1 = (
        "SELECT NAME, EMAIL, LOCATION, SCORE, RESUME FROM EMPLOYEES ORDER BY SCORE DESC"
    )
    cur.execute(query1)
    resumes = cur.fetchall()

    if not resumes:
        st.info("No shortlisted resumes have been recorded yet.")
    else:
        cols = st.columns((1, 2, 2, 1))
        headers = ["Name", "Email", "Location", "Resume"]
        for col, header in zip(cols, headers):
            col.write(header)

        for index, row in enumerate(resumes):
            col1, col2, col3, col4 = st.columns((1, 2, 2, 1))
            col1.write(row[0])
            col2.write(row[1])
            col3.write(row[2])

            show_button = col4.empty()
            if show_button.button("View", key=f"resume_{index}", type="primary"):
                st.write("Resume record available for review.")
