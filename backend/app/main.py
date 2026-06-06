from fastapi import FastAPI, UploadFile, File
import os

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

    return{
        "file" : file.filename,
        "status" : "Uploaded successfully"
    }
    