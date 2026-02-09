from typing import Dict, Any

from app.rag.retriever import Retriever
from app.rag.generator import LLMGenerator
from app.rag.prompts import (
    build_cover_letter_prompt,
    build_recruiter_email_prompt,
    build_skill_gap_prompt,
)


class RAGOrchestrator:
    """
    Orchestrates the full RAG pipeline:
    retrieve -> prompt -> generate
    """

    def __init__(self, top_k: int = 5):
        self.retriever = Retriever(top_k=top_k)
        self.generator = LLMGenerator()

    def analyze_job(self, job_description: str) -> Dict[str, Any]:
        """
        Generate job-aware career artifacts.
        """
        if not job_description or not job_description.strip():
            raise ValueError("Job description cannot be empty.")

        # 1. Retrieve relevant resume context
        resume_chunks = self.retriever.retrieve(job_description)

        if not resume_chunks:
            raise RuntimeError("No relevant resume content retrieved.")

        # 2. Build prompts
        cover_letter_prompt = build_cover_letter_prompt(
            job_description, resume_chunks
        )

        email_prompt = build_recruiter_email_prompt(
            job_description, resume_chunks
        )

        skill_gap_prompt = build_skill_gap_prompt(
            job_description, resume_chunks
        )

        # 3. Generate outputs
        cover_letter = self.generator.generate(cover_letter_prompt)
        recruiter_email = self.generator.generate(email_prompt)
        skill_gaps = self.generator.generate(skill_gap_prompt)

        # 4. Structured response
        return {
            "cover_letter": cover_letter,
            "recruiter_email": recruiter_email,
            "skill_gaps": skill_gaps,
            "retrieved_sections": [
                c["section"] for c in resume_chunks
            ],
        }
