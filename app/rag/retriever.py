from typing import List, Dict

from app.rag.embedder import Embedder
from app.rag.vector_store import VectorStore


class Retriever:
    """
    Job-aware retriever that fetches relevant resume chunks
    for a given job description.
    """

    def __init__(self, top_k: int = 5):
        self.embedder = Embedder()
        self.store = VectorStore()
        self.top_k = top_k

    def retrieve(self, job_description: str) -> List[Dict]:
        """
        Retrieve top-k relevant resume chunks for a job description.
        """
        if not job_description or not job_description.strip():
            raise ValueError("Job description is empty.")

        # 1. Embed job description
        job_vector = self.embedder.embed_text(job_description)

        # 2. Query vector store
        results = self.store.query(
            query_embedding=job_vector,
            top_k=self.top_k
        )

        # 3. Basic sanity filtering
        filtered = [
            r for r in results
            if r["text"] and len(r["text"].strip()) > 50
        ]

        return filtered
