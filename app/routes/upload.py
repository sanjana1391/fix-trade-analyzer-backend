from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.zip_service import extract_zip
import os

router = APIRouter()

@router.post("/upload")
async def upload_zip(file: UploadFile = File(...)):
    if not file.filename.endswith(".zip"):
        raise HTTPException(status_code=400, detail="Only .zip files are allowed")

    upload_dir = "uploads"
    os.makedirs(upload_dir, exist_ok=True)

    file_path = os.path.join(upload_dir, file.filename)

    with open(file_path, "wb") as f:
        f.write(await file.read())

    extracted_files = extract_zip(file_path, upload_dir)

    return {
        "message": "ZIP uploaded and extracted successfully",
        "zip_file": file.filename,
        "extracted_file_count": len(extracted_files),
        "files": extracted_files
    }
