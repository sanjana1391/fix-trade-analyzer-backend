import zipfile
import os

def extract_zip(zip_path: str, extract_to: str):
    extracted_files = []

    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        for file_name in zip_ref.namelist():
            # Avoid extracting directories
            if not file_name.endswith("/"):
                zip_ref.extract(file_name, extract_to)
                extracted_files.append(file_name)

    return extracted_files
