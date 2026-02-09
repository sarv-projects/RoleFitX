from typing import List, Dict
import chromadb
from chromadb.config import Settings


class VectorStore:
    """
    Wrapper around ChromaDB for resume chunk storage and retrieval.
    """

    def __init__(self, persist_dir: str = "data/chroma"):
        self.client = chromadb.Client(
            Settings(
                persist_directory=persist_dir,
                anonymized_telemetry=False
            )
        )

        self.collection = self.client.get_or_create_collection(
            name="resume_chunks"
        )

    def add_chunks(self, chunks: List[Dict], embeddings: List[List[float]]):
        """
        Store resume chunks and their embeddings.
        """
        ids = [f"chunk_{i}" for i in range(len(chunks))]
        documents = [c["text"] for c in chunks]
        metadatas = [{"section": c["section"]} for c in chunks]

        self.collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas,
            embeddings=embeddings
        )

        # No explicit persist call needed in new Chroma versions

    def query(self, query_embedding: List[float], top_k: int = 5) -> List[Dict]:
        """
        Retrieve top-k most relevant resume chunks.
        """
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

        retrieved = []
        for i in range(len(results["documents"][0])):
            retrieved.append({
                "text": results["documents"][0][i],
                "section": results["metadatas"][0][i]["section"],
                "score": results["distances"][0][i]
            })

        return retrieved
