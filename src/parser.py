import os
from PyPDF2 import PdfReader

def read_text_file(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

def read_pdf_file(file_path: str) -> str:
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

def parse_input(file_path: str) -> str:
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    if file_path.lower().endswith(".pdf"):
        return read_pdf_file(file_path)

    return read_text_file(file_path)

def normalize_text(text: str) -> str:
    text = text.replace("\n", " ")
    text = " ".join(text.split())
    return text.lower()