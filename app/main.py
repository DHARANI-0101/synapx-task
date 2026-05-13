import os
import shutil

from fastapi import FastAPI, UploadFile, File

from app.parser import (
    extract_text_from_pdf,
    extract_text_from_txt
)

from app.extractor import extract_fields
from app.validator import validate_fields
from app.router import determine_route


app = FastAPI()

UPLOAD_DIR = "samples"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "Autonomous Insurance Claims Processing Agent"
    }


@app.post("/process-claim")
async def process_claim(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    if file.filename.endswith(".pdf"):
        text = extract_text_from_pdf(file_path)

    elif file.filename.endswith(".txt"):
        text = extract_text_from_txt(file_path)

    else:
        return {
            "error": "Unsupported file format"
        }

    extracted_fields, fraud_detected = extract_fields(text)

    missing_fields = validate_fields(extracted_fields)

    recommended_route, reasoning = determine_route(
        extracted_fields,
        missing_fields,
        fraud_detected
    )

    response = {
        "extractedFields": extracted_fields,
        "missingFields": missing_fields,
        "recommendedRoute": recommended_route,
        "reasoning": reasoning
    }

    return response
