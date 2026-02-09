from fastapi import APIRouter, HTTPException, UploadFile, File
import tempfile
import os

from app.api.schemas import AnalyzeRequest, AnalyzeResponse
from app.rag.orchestrator import RAGOrchestrator
from app.utils.file_loader import load_resume
from app.rag.chunker import chunk_resume
from app.rag.embedder import Embedder
from app.rag.vector_store import VectorStore

router = APIRouter()
rag = RAGOrchestrator(top_k=5)


@router.post("/index-resume")
def index_resume(file: UploadFile = File(...)):
    if not file.filename.lower().endswith((".pdf", ".txt")):
        raise HTTPException(status_code=400, detail="Only PDF or TXT supported")

    try:
        # save temp file
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp.write(file.file.read())
            tmp_path = tmp.name

        # load + process
        text = load_resume(tmp_path)
        chunks = chunk_resume(text)

        embedder = Embedder()
        embeddings = embedder.embed_texts([c["text"] for c in chunks])

        store = VectorStore()
        store.collection.delete(where={})  # clear previous resume
        store.add_chunks(chunks, embeddings)

        return {"status": "Resume indexed successfully"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


@router.post("/analyze", response_model=AnalyzeResponse)
def analyze_resume(request: AnalyzeRequest):
    try:
        return rag.analyze_job(request.job_description)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
