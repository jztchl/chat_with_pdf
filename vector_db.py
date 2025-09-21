from pinecone import Pinecone
from dotenv import load_dotenv
import os
load_dotenv()
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")

pc =  Pinecone(api_key=PINECONE_API_KEY)
index_name = "pdf-chat"
if not pc.has_index(index_name):
    pc.create_index_for_model(
        name=index_name,
        cloud="aws",
        region="us-east-1",
        embed={
            "model":"llama-text-embed-v2",
            "field_map":{"text": "chunk_text"}
        }
    )
index = pc.Index(index_name)


def upsert_chunks(chunks, pdf_name):
    chunks_data = [
        {
            "_id": f"{pdf_name}_{i}",  # unique id
            "chunk_text": chunk,
            "text":chunk,
            "pdf": pdf_name,           # metadata
            "chunk_id": i              # metadata
        }
        for i, chunk in enumerate(chunks)
    ]

    index.upsert_records("pdf-chat", chunks_data)



