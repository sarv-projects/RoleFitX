from typing import List
from sentence_transformers import SentenceTransformer


class Embedder:
    """
    Wrapper around sentence-transformers embedding model.
    """

    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def embed_text(self, text: str) -> List[float]:
        """
        Embed a single text string.
        """
        vector = self.model.encode(text, normalize_embeddings=True)
        return vector.tolist()

    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        """
        Embed multiple texts.
        """
        vectors = self.model.encode(texts, normalize_embeddings=True)#cosine similarity == dot product,via normalize
        return [v.tolist() for v in vectors]
