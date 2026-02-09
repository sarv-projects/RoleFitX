import re
from typing import List, Dict


SECTION_HEADERS = [
    "education",
    "experience",
    "internship",
    "projects",
    "skills",
    "certifications",
    "achievements",
    "summary",
]


def chunk_resume(text: str) -> List[Dict[str, str]]:
    """
    Split resume text into semantic chunks based on section headers.
    """
    chunks = []

    current_section = "general"
    current_lines = []

    for line in text.split("\n"):
        normalized = line.strip().lower()

        if _is_section_header(normalized):
            # save previous section
            if current_lines:
                chunks.append({
                    "section": current_section,
                    "text": "\n".join(current_lines).strip()
                })
                current_lines = []

            current_section = normalized
        else:
            current_lines.append(line)

    # last section
    if current_lines:
        chunks.append({
            "section": current_section,
            "text": "\n".join(current_lines).strip()
        })

    return chunks


def _is_section_header(line: str) -> bool:
    """
    Check if a line matches a known resume section header.
    """
    clean = re.sub(r"[^a-z ]", "", line)
    return clean in SECTION_HEADERS
