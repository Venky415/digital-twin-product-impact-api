import shutil
from pathlib import Path
from fastapi import UploadFile

ANALYTICS_DIR = Path("data/analytics")

def save_analytics_file(file: UploadFile) -> str:
    ANALYTICS_DIR.mkdir(parents=True, exist_ok=True)
    file_path = ANALYTICS_DIR / file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return str(file_path)
