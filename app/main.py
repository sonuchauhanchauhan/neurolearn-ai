from fastapi import FastAPI, UploadFile, File
from app.services.pdf_service import extract_text_from_pdf
from app.utils.text_utils import clean_text, chunk_text

app = FastAPI()

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    raw_text = extract_text_from_pdf(file.file)
    cleaned_text = clean_text(raw_text)
    chunks = chunk_text(cleaned_text)

    return {
        "filename": file.filename,
        "chunks_created": len(chunks)
    }