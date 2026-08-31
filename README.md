# Resume Screening & Job Matching

This project is a portfolio-style hiring workflow that combines resume processing, text-based matching, and machine learning to shortlist candidates for a job role. It is designed to demonstrate how a practical recruitment pipeline can be structured in a clean, readable, and reusable way.

## Project focus

- upload and parse candidate resumes
- match skills against HR requirements
- classify resumes into job categories
- store shortlisted results in MySQL
- review results through a Streamlit dashboard

## Repository structure

```text
Resume_Screening_Job_Matching/
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── app/
│   ├── README.md
│   ├── config.py
│   ├── HR.py
│   ├── Upload_Resume.py
│   └── pages/
│       └── Show Resumes.py
├── models/
│   ├── README.md
│   ├── cv.pickle
│   └── RF.joblib.zip
├── notebooks/
│   ├── README.md
│   └── model_training.ipynb
├── sql/
│   ├── README.md
│   ├── SQL.txt
│   ├── q1.sql
│   └── q2.sql
├── docs/
│   └── README.md
└── .venv/ (optional local environment)
```

## Main components

- `app/`: Streamlit application entry points and dashboard pages
- `models/`: trained model artifacts and feature pickles
- `notebooks/`: model-building and experimentation notebook
- `sql/`: database schema and SQL helper scripts
- `docs/`: supporting documentation and references

## Workflow

1. HR enters a role and minimum experience requirement
2. Candidates upload resumes through the UI
3. Resume text is cleaned and converted into model-ready features
4. A TF-IDF + ML pipeline predicts the best-fit category
5. Matching candidates are stored and reviewed in the shortlist dashboard

## Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd Resume_Screening_Job_Matching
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

### 4. Configure database variables

Set the required environment variables before running the app:

```bash
export MYSQL_USER=root
export MYSQL_PASSWORD=password
export MYSQL_HOST=127.0.0.1
export MYSQL_DATABASE=resumes
export MYSQL_AUTH_PLUGIN=mysql_native_password
export RESUME_PREVIEW_DIR=./resume_previews
```

### 5. Run the app

```bash
streamlit run app/Upload_Resume.py
streamlit run app/HR.py
```

## Notes

This application is structured to be easy to maintain and extend. It is a practical example of an ML-powered hiring workflow that can be adapted for more advanced analytics, better resume parsing, or a production-ready recruitment system.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

