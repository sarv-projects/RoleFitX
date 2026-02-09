from app.utils.file_loader import load_resume
from app.rag.chunker import chunk_resume
from app.rag.embedder import Embedder
from app.rag.vector_store import VectorStore

# Load + chunk resume
text = load_resume(
    "/mnt/c/Users/Sonali/Desktop/desktop/folder connecting books on pc to drive/interview/sarvesh resumellm.pdf"
)
chunks = chunk_resume(text)

# Embed chunks
embedder = Embedder()
chunk_texts = [c["text"] for c in chunks]
embeddings = embedder.embed_texts(chunk_texts)

# Store
store = VectorStore()
store.add_chunks(chunks, embeddings)

# Query with fake JD
job_vector = embedder.embed_text("Backend intern with Django and REST APIs")
results = store.query(job_vector, top_k=3)

for r in results:
    print(r["section"], "→", r["text"][:200])
