import os
import pdfplumber

class UnsupportedFileTypeError(Exception):
    pass


def load_resume(file_path: str) -> str:
    """
    Load resume from PDF or TXT and return clean text.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    _, ext = os.path.splitext(file_path)
    ext = ext.lower()

    if ext == ".pdf":
        text = _load_pdf(file_path)
    elif ext == ".txt":
        text = _load_txt(file_path)
    else:
        raise UnsupportedFileTypeError(
            f"Unsupported file type: {ext}. Only PDF and TXT are supported."
        )

    text = _normalize_text(text)

    if not text.strip():
        raise ValueError("Resume file is empty or could not be parsed.")

    return text


def _load_pdf(file_path: str) -> str:
    text_chunks = []

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text_chunks.append(page_text)

    return "\n".join(text_chunks)


def _load_txt(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def _normalize_text(text: str) -> str:
    """
    Normalize whitespace and line breaks.
    """
    lines = [line.strip() for line in text.splitlines()]
    lines = [line for line in lines if line]  # drop empty lines
    return "\n".join(lines)
