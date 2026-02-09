from app.rag.prompts import build_cover_letter_prompt
from app.rag.retriever import Retriever

jd = "Backend Intern role requiring Django and REST APIs"

retriever = Retriever(top_k=3)
chunks = retriever.retrieve(jd)

prompt = build_cover_letter_prompt(jd, chunks)
print(prompt)
