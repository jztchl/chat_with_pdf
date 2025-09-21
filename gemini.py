
from google import genai
from google.genai import types
from dotenv import load_dotenv
import os
load_dotenv()
client = genai.Client()

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain how AI works in a few words",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_budget=0) # Disables thinking
    ),
)
print(response.text)


def query_pdf_chat(query, top_k=5):
    from vector_db import index
    results = index.search(
    namespace="pdf-chat", 
    query={
        "inputs": {"text": query}, 
        "top_k": 2
    },
    fields=["text", "pdf", "chunk_id"]
)
    print("Search results:", results)
    matches = results['result']['hits']
    context = "\n".join(f"[{m['_id']}] {m['fields'].get('text','')}" for m in matches)

    response = client.models.generate_content(
         model="gemini-2.5-flash",
        contents=f"Answer the question using the context provided. Do NOT say 'based on the provided context' or mention PDFs. Just answer naturally.\n\nContext:\n{context}\n\nQuestion: {query}",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_budget=1) # Disables thinking
    ),
    )
    return response.text
