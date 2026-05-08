import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Store vectors globally
index = faiss.IndexFlatL2(384)
documents = []


def add_documents(texts):
    global documents

    embeddings = model.encode(texts)
    index.add(np.array(embeddings))

    documents.extend(texts)


def search(query, top_k=5):
    query_embedding = model.encode([query])
    D, I = index.search(np.array(query_embedding), top_k)

    results = []
    for idx in I[0]:
        if idx < len(documents):
            results.append(documents[idx])

    return results