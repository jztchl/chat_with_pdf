import pdfplumber
from langchain.text_splitter import RecursiveCharacterTextSplitter

def extract_and_chunk(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        full_text = "\n".join(page.extract_text() for page in pdf.pages)

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    return splitter.split_text(full_text)
