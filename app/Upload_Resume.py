import tempfile
import pickle
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
import mysql.connector

from config import get_db_config


def clean(df):
    df["Resume"] = df["Resume"].apply(lambda x: x.lower())
    for char in ";?.:!,":
        df["Resume"] = df["Resume"].str.replace(char, "")
    df["Resume"] = df["Resume"].str.replace("    ", " ")
    df["Resume"] = df["Resume"].str.replace('"', "")
    df["Resume"] = df["Resume"].apply(lambda x: x.replace("\t", " "))
    df["Resume"] = df["Resume"].str.replace("'s", "")
    df["Resume"] = df["Resume"].apply(lambda x: x.replace("\n", " "))
    stop_words = list(stopwords.words("english"))
    for word in stop_words:
        df["Resume"] = df["Resume"].str.replace(rf"\b{word}\b", "")
    return df


st.set_page_config(page_title="Resume Screening Portal", page_icon="📄")

mydb = mysql.connector.connect(**get_db_config())
cur = mydb.cursor()

try:
    cur.execute("SELECT POSITION FROM HR")
    position_row = cur.fetchall()
    if not position_row:
        st.warning(
            "Please save a job requirement in the HR dashboard before uploading resumes."
        )
        st.stop()
    position_name = position_row[0][0]
except Exception as exc:
    st.error(f"Unable to load the hiring requirement: {exc}")
    st.stop()

query2 = "SELECT skills FROM skills WHERE LOWER(position) = %s"
cur.execute(query2, (position_name.lower(),))
skills = cur.fetchall()
if not skills:
    st.warning("No matching skill set found for the selected position.")
    st.stop()

skill_value = skills[0][0]
position_title = f"HR requirement: {position_name.upper()}"
keyword_label = f"Main keywords:\n{skill_value.upper()}"

st.title("Resume Screening Portal")
st.header(position_title)
st.header(keyword_label)
st.subheader("Upload a candidate resume")
st.write("Accepted formats: PDF, DOCX, TXT")

with st.form("Registration Form"):
    email = st.text_input(
        "Email Address", placeholder="Please enter your email address"
    )
    fullName = st.text_input("Full Name", placeholder="Please enter your full name")
    mobile = st.text_input("Mobile", placeholder="Please enter your mobile number")
    location = st.text_input("Location", placeholder="Please enter your location")
    uploaded_file = st.file_uploader(
        "Resume", type=["pdf", "docx", "txt"], accept_multiple_files=False
    )
    submitted = st.form_submit_button("Submit")

if submitted and uploaded_file:
    try:
        content = ""
        with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
            fp = Path(tmp_file.name)
            fp.write_bytes(uploaded_file.getvalue())

            if uploaded_file.type == "text/plain":
                content = uploaded_file.getvalue().decode("utf-8", errors="ignore")
            elif uploaded_file.type == "application/pdf":
                import PyPDF2

                with open(tmp_file.name, "rb") as pdf_file:
                    reader = PyPDF2.PdfReader(pdf_file)
                    for page in reader.pages:
                        text = page.extract_text() or ""
                        content += text
            elif (
                uploaded_file.type
                == "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            ):
                import docx2txt

                content = docx2txt.process(tmp_file.name)

        frame = pd.DataFrame({"Resume": [content]})
        frame = clean(frame)

        skills_list = [
            item.strip().lower() for item in skill_value.split(",") if item.strip()
        ]
        score = sum(1 for skill in skills_list if skill in content.lower())
        total_skill_count = max(len(skills_list), 1)
        score = round((score / total_skill_count) * 100, 2)

        with open("cv.pickle", "rb") as model_file:
            cv = pickle.load(model_file)

        cv1 = TfidfVectorizer(max_features=20000)
        transformed_resume = cv1.fit_transform(frame["Resume"])
        tfidf_df = pd.DataFrame(
            transformed_resume.T.todense(),
            index=cv1.get_feature_names_out(),
            columns=["tfidf"],
        )

        model = joblib.load("RF.joblib")

        all_features = cv.get_feature_names_out()
        current_features = cv1.get_feature_names_out()
        feature_map = {}
        for feature in all_features:
            if feature in current_features:
                feature_map[feature] = tfidf_df.loc[feature, "tfidf"]
            else:
                feature_map[feature] = 0

        feature_frame = pd.DataFrame(
            [list(feature_map.values())], columns=list(feature_map.keys())
        )
        from scipy.sparse import csr_matrix

        sparse_matrix = csr_matrix(feature_frame.astype(float).values)
        prediction = model.predict(sparse_matrix)

        category_map = {
            0: "ACCOUNTANT",
            1: "ADVOCATE",
            2: "AGRICULTURE",
            3: "APPAREL",
            4: "ARTS",
            5: "AUTOMOBILE",
            6: "AVIATION",
            7: "ADVOCATE",
            8: "ARTS",
            9: "AUTOMATION TESTING",
            10: "BANKING",
            11: "BPO",
            12: "BUSINESS-DEVELOPMENT",
            13: "BLOCKCHAIN",
            14: "BUSINESS ANALYST",
            15: "CHEF",
            16: "CONSTRUCTION",
            17: "CONSULTANT",
            18: "CIVIL ENGINEER",
            19: "DESIGNER",
            20: "DIGITAL-MEDIA",
            21: "DATA SCIENCE",
            22: "DATABASE",
            23: "DEVOPS ENGINEER",
            24: "DOTNET DEVELOPER",
            25: "ENGINEERING",
            26: "ETL DEVELOPER",
            27: "ELECTRICAL ENGINEERING",
            28: "FINANCE",
            29: "FITNESS",
            30: "HEALTHCARE",
            31: "HR",
            32: "HADOOP",
            33: "HEALTH AND FITNESS",
            34: "INFORMATION-TECHNOLOGY",
            35: "JAVA DEVELOPER",
            36: "MECHANICAL ENGINEER",
            37: "NETWORK SECURITY ENGINEER",
            38: "OPERATIONS MANAGER",
            39: "PMO",
            40: "PUBLIC-RELATIONS",
            41: "PYTHON DEVELOPER",
            42: "SALES",
            43: "SAP DEVELOPER",
            44: "SALES",
            45: "TEACHER",
            46: "TESTING",
            47: "WEB DESIGNING",
        }

        predicted_category = category_map.get(int(prediction[0]), "UNKNOWN")
        st.header(f"The resume matches the {predicted_category.upper()} category.")

        if predicted_category.lower() == position_name.lower():
            query = "INSERT INTO employees (Name, Email, Resume, score, location, category) VALUES (%s, %s, %s, %s, %s, %s)"
            with open(tmp_file.name, "rb") as resume_file:
                resume_binary = resume_file.read()
            cur.execute(
                query,
                (
                    fullName,
                    email,
                    resume_binary,
                    score,
                    location,
                    predicted_category.upper(),
                ),
            )
            mydb.commit()
            st.success("Resume submitted and shortlisted successfully.")
        else:
            st.info(
                "This resume does not match the current job requirement and was not shortlisted."
            )
    except Exception as exc:
        st.error(f"Submission failed: {exc}")
else:
    if submitted:
        st.warning("Please upload a resume before submitting.")
