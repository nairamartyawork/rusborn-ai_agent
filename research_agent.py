import requests
from utils.vector_db import add_documents, search


# ===============================
#  FETCH REAL PAPERS
# ===============================
def fetch_research_papers(topic):
    url = "https://api.semanticscholar.org/graph/v1/paper/search"

    params = {
        "query": topic,
        "limit": 10,
        "fields": "title,abstract,year,authors,url"
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        print("❌ API Error")
        return []

    data = response.json()

    papers = []

    for paper in data.get("data", []):
        papers.append({
            "title": paper.get("title", ""),
            "abstract": paper.get("abstract", ""),
            "url": paper.get("url", "")
        })

    return papers


# ===============================
#  CHUNKING
# ===============================
def chunk_text(text, chunk_size=300):
    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)

    return chunks


# ===============================
#  BUILD VECTOR DB
# ===============================
def build_knowledge_base(papers):
    all_chunks = []

    for p in papers:
        text = f"{p['title']} {p['abstract']}"
        chunks = chunk_text(text)
        all_chunks.extend(chunks)

    add_documents(all_chunks)


# ===============================
#  RAG CONTEXT
# ===============================
def get_relevant_context(query):
    results = search(query, top_k=5)

    context = "\n".join(results)

    return context


# ===============================
#  MAIN FUNCTION (USE THIS)
# ===============================
def research_pipeline(topic):
    print(" Fetching real research papers...")

    papers = fetch_research_papers(topic)

    if not papers:
        return "", []

    print(" Building vector DB...")

    build_knowledge_base(papers)

    print(" Retrieving relevant context...")

    context = get_relevant_context(topic)

    return context, papers