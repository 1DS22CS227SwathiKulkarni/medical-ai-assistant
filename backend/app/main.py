from fastapi import FastAPI, UploadFile, File
import os
from app.services.pdf_service import extract_text_from_pdf
from app.rag.chunker import chunk_text
from app.rag.embedding_service import generate_embeddings
from app.rag.vector_store import store_chunks

app = FastAPI()

upload_folder = "uploads"

os.makedirs(upload_folder, exist_ok=True)


@app.get("/")
def home():
    return{
        "message" : "Medical AI Assistant is running"
    }

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    file_path = os.path.join(upload_folder, file.filename)

    with open(file_path, "wb") as buffer:
        content = await file.read()
        buffer.write(content)

        extracted_text = extract_text_from_pdf(file_path)

        chunks = chunk_text(extracted_text)

        embeddings = generate_embeddings(chunks)

    return{
        "file" : file.filename,
        "number_of_chunks" : len(chunks),
        "embedding_dimension" : len(embeddings[0]),
        "first_embedding" : embeddings[0][:10].tolist()
    }
    