from fastapi import FastAPI, UploadFile, File

app = FastAPI()

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    content = await file.read()
    file_size = len(content)

    return {
        "filename": file.filename,
        "file_size_bytes": file_size,
        "message": "File received successfully"
    }