import shutil
from pathlib import Path
from fastapi import UploadFile

DOCS_DIR = Path("data/docs")

def save_doc_file(file: UploadFile) -> str:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    file_path = DOCS_DIR / file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return str(file_path)
