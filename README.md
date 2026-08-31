# Resume Screening & Job Matching

A personal project focused on building a practical hiring workflow using machine learning and a simple web interface. This app helps match resumes against job requirements by extracting keywords, scoring candidate profiles, and organizing shortlisted results in a structured way.

The goal of this project is to make the hiring process faster and more consistent while keeping the workflow easy to use for both HR teams and candidates.

## What this project does

This project combines:

- resume parsing and text cleaning
- keyword-based matching with job requirements
- resume classification using a trained ML model
- a Streamlit interface for candidate upload and HR review
- MySQL storage for shortlisted candidate details

It is designed as a portfolio-style application to demonstrate applied ML, data processing, and workflow design in a realistic business use case.

## Project highlights

- Candidate resumes can be uploaded through a web form
- HR can enter the required job role and minimum experience
- The system compares the resume against job-specific keywords
- Matching resumes are shortlisted and saved to the database
- Shortlisted candidates can be reviewed in a score-based list

## Tech stack

- Python
- Streamlit
- scikit-learn
- joblib
- pandas
- NumPy
- MySQL
- NLTK
- TF-IDF feature extraction

## Project structure

```text
resume-screening/
├── HR.py
├── Upload_Resume.py
├── model_training.ipynb
├── requirements.txt
├── LICENSE
├── README.md
├── SQL.txt
├── q1.sql
├── q2.sql
├── cv.pickle
├── RF.joblib.zip
├── pages/
│   └── Show Resumes.py
└── .gitignore
```

## How the workflow works

1. HR enters the target role and experience requirement
2. Candidates upload their resumes through the Streamlit interface
3. The resume text is cleaned and processed
4. Relevant skills are matched against the job requirement keywords
5. The trained model predicts the best job category for the resume
6. Relevant candidates are stored in MySQL and shown to the HR dashboard

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/karunakar2004l-maker/Resume-Screening-Job-Matching.git
cd resume-screening
```

### 2. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file or export these variables before running the app:

```bash
export MYSQL_USER=root
export MYSQL_PASSWORD=password
export MYSQL_HOST=127.0.0.1
export MYSQL_DATABASE=resumes
export MYSQL_AUTH_PLUGIN=mysql_native_password
export RESUME_PREVIEW_DIR=./resume_previews
```

On Windows PowerShell:

```powershell
$env:MYSQL_USER="root"
$env:MYSQL_PASSWORD="password"
$env:MYSQL_HOST="127.0.0.1"
$env:MYSQL_DATABASE="resumes"
$env:MYSQL_AUTH_PLUGIN="mysql_native_password"
$env:RESUME_PREVIEW_DIR="./resume_previews"
```

### 5. Set up MySQL

This project expects a MySQL database named `resumes` and a table structure consistent with the SQL scripts in the repo.

Use the SQL files in this project as a reference:

- `SQL.txt`
- `q1.sql`
- `q2.sql`

### 6. Run the app

Start the candidate resume upload page:

```bash
streamlit run Upload_Resume.py
```

Start the HR dashboard:

```bash
streamlit run HR.py
```

## Notes

This project is intended as a practical, educational, and portfolio-friendly application. It demonstrates a full workflow for automated screening using a lightweight ML pipeline and a browser-based interface.

The app is a useful starting point for building more advanced hiring tools with:

- better resume parsing
- larger labeled datasets
- more robust model evaluation
- employer-side analytics and filtering

## Data sources

This project was built with resume datasets from public sources, including:

- Kaggle resume dataset collections for classification and skill matching tasks

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

## Acknowledgment

This project is built as a personal portfolio application to explore AI-assisted hiring, recruitment automation, and practical ML workflows in real-world business scenarios.

