from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import shutil, os
from parser import parse_death_certificate
from doc_generator import generate_all_docs

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ------------------------
# Upload + parse
# ------------------------
@app.post("/parse")
async def parse_cert(file: UploadFile = File(...)):
    path = f"{UPLOAD_DIR}/{file.filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    data = parse_death_certificate(path)
    return data


# ------------------------
# Generate legal docs
# ------------------------
@app.post("/generate-docs")
def generate_docs(data: dict):
    docs = generate_all_docs(data)
    return docs
