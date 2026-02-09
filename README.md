# RoleFitX

RoleFitX is a contextual RAG-based  tool that helps generate job-specific career content like cover letters, recruiter emails, and skill gap notes using your resume and a job description.

You upload your resume once, paste a job description, and it generates tailored outputs grounded in your actual resume content.


---

## What it does

- Upload a resume (PDF or TXT)
- Indexes the resume into semantic sections
- Retrieves only relevant parts of the resume for a given job
- Generates:
  - Tailored cover letter
  - Recruiter outreach email
  - Skill gap analysis

The resume is treated as searchable data, not just prompt text.

---

## How it works (high level)

1. Resume is uploaded and parsed
2. Resume is split into meaningful sections (experience, projects, skills, etc.)
3. Sections are embedded and stored in a local vector database
4. When a job description is provided:
   - The most relevant resume sections are retrieved
   - Only those sections are sent to the language model
5. Outputs are generated based on retrieved context

This keeps generation job-aware and grounded.

---

## Tech stack

- Python 3.10+
- FastAPI (backend API)
- Streamlit (UI)
- ChromaDB (vector storage)
- sentence-transformers (embeddings)
- Gemini API (text generation)

The UI is a thin client,as we use Streamlit. All logic lives in the backend.

---


## Running locally

### 1. Create virtual environment


1.Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```
2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Set environment variable
```bash
export  GEMINI_API_KEY="your_api_key_here"
```
4. Start backend
```bash
uvicorn app.main:app --reload
```
5. Start UI:
```bash
streamlit run ui/streamlit_app.py
```


---

## Notes ##

- No user accounts or authentication, as its designed for single-user usage

- No resume data is sent to third-party services except during text generation