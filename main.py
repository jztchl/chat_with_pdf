from fastapi import FastAPI,UploadFile, File
from dotenv import load_dotenv
import os 
from pdf_extraction import extract_and_chunk
import datetime 
from pydantic import BaseModel
from gemini import query_pdf_chat
load_dotenv()

app = FastAPI()

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.post("/upload_pdf/")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        return {"error": "Only PDF files are allowed"}
    now=datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    temp_pdf_path = f"temp_uploaded_{now}.pdf"
    file_content = await file.read()
    with open(temp_pdf_path, "wb") as f:
        f.write(file_content)
    try:
       chunks = extract_and_chunk(temp_pdf_path)
       from vector_db import upsert_chunks 
       for chunk in chunks:
           print(chunk)
       upsert_chunks(chunks, "uploaded_pdf")
    except Exception as e:
        return {"error": str(e)}
    finally:
        os.remove(temp_pdf_path)
    return {"message": "PDF processed and chunks stored", "num_chunks": len(chunks)}

@app.post("/upload_pdf1/")
async def upload_pdf(file: UploadFile = File(...)):
    return {"filename": file.filename, "size": len(await file.read())}


class QueryRequest(BaseModel):
    query: str

@app.post("/query/")
async def query_pdf(request: QueryRequest):
    print("Query received:", request.query)
   
    answer = query_pdf_chat(request.query)
    return {"query": request.query, "answer": answer}   