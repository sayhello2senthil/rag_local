import os
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
from ollama_client import ask_llm
from models import ChatRequest, ChatResponse
from ingest import ingest_document
from vector_store import list_collections
from fastapi import UploadFile, File, Form
from retrieval import retrieve_context


app = FastAPI()

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    files = os.listdir(UPLOAD_FOLDER)
    collections = list_collections()
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "files": files, "collections": collections}
    )


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    
    question = request.question
    collection = request.collection

    # choose collection (for now default)
    print("Question:", question)
    print("Collection:", collection)

    #chunks = retrieve_context(collection, question)
    documents, sources = retrieve_context(collection, question)
    # combine chunks into context
    context = "\n\n".join(documents)

    answer = ask_llm(question, context)
  

    return {
        "answer": answer,
        "sources": sources
    }

@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    collection: str = Form("default")
):
    
    print("Collection received:", collection)
    path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(path, "wb") as f:
        content = await file.read()
        f.write(content)


    # Run ingestion pipeline
    ingest_document(path, file.filename, collection)

    return {"message": "uploaded and indexed"}

@app.get("/collections")
def get_collections():

    collections = list_collections()

    return {"collections": collections}