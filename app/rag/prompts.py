from typing import List, Dict


def _format_context(chunks: List[Dict]) -> str:
    """
    Format retrieved resume chunks into readable context.
    """
    formatted = []
    for i, chunk in enumerate(chunks, 1):
        formatted.append(
            f"[{i}] Section: {chunk['section']}\n{chunk['text']}"
        )
    return "\n\n".join(formatted)


def build_cover_letter_prompt(
    job_description: str,
    resume_chunks: List[Dict]
) -> str:
    context = _format_context(resume_chunks)

    return f"""
You are a professional career assistant.

Rules:
- Use ONLY the provided resume context.
- Do NOT invent experience.
- Keep tone professional and concise.
- Tailor the letter specifically to the job.

JOB DESCRIPTION:
{job_description}

RELEVANT RESUME CONTEXT:
{context}

TASK:
Write a tailored cover letter for this job.
""".strip()


def build_recruiter_email_prompt(
    job_description: str,
    resume_chunks: List[Dict]
) -> str:
    context = _format_context(resume_chunks)

    return f"""
You are helping draft a professional recruiter outreach email.

Rules:
- Be polite and concise.
- Mention relevant experience only.
- Do not exaggerate or fabricate details.

JOB DESCRIPTION:
{job_description}

RELEVANT RESUME CONTEXT:
{context}

TASK:
Write a short professional email expressing interest in this role.
""".strip()


def build_skill_gap_prompt(
    job_description: str,
    resume_chunks: List[Dict]
) -> str:
    context = _format_context(resume_chunks)

    return f"""
You are an expert career advisor.

Rules:
- Compare job requirements with resume context.
- Identify missing or weak skills.
- Be specific and actionable.

JOB DESCRIPTION:
{job_description}

RELEVANT RESUME CONTEXT:
{context}

TASK:
List the key skill gaps between the resume and the job.
Provide brief suggestions to address them.
""".strip()
