import os
from pathlib import Path


def get_db_config():
    return {
        "user": os.getenv("MYSQL_USER", "root"),
        "password": os.getenv("MYSQL_PASSWORD", "password"),
        "host": os.getenv("MYSQL_HOST", "127.0.0.1"),
        "database": os.getenv("MYSQL_DATABASE", "resumes"),
        "auth_plugin": os.getenv("MYSQL_AUTH_PLUGIN", "mysql_native_password"),
    }


def get_resume_preview_dir() -> Path:
    directory = Path(os.getenv("RESUME_PREVIEW_DIR", "./resume_previews"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory
