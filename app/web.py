from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from pathlib import Path

from app.scanner import scan_documents
from app.parser import read_document
from app.chunker import chunk_text
from app.search import search_chunks, extract_relevant_sentences

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent.parent
DOCS_PATH = BASE_DIR / "data" / "docs"

templates = Jinja2Templates(directory="templates")


def load_chunks():
    files = scan_documents(DOCS_PATH)
    all_chunks = []

    for file in files:
        text = read_document(file)
        chunks = chunk_text(text)

        for chunk in chunks:
            all_chunks.append({
                "file_name": file.name,
                "text": chunk
            })

    return all_chunks


ALL_CHUNKS = load_chunks()


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/ask")
def ask(request: Request, question: str = Form(...)):
    all_chunks = ALL_CHUNKS

    matches = search_chunks(all_chunks, question)

    answer = None
    file_name = None

    if matches:
        best_match = matches[0]
        file_name = best_match["file_name"]

        sentences = extract_relevant_sentences(best_match["text"], question)

        if sentences:
            answer = sentences[0]

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "question": question,
            "answer": answer,
            "file": file_name
        },
    )