import os
import pandas as pd
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

# =========================
# CONFIG
# =========================
CSV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "twcs_clean_rag_ready.csv")
DB_LOCATION = os.environ.get("CHROMA_DB_DIR", "./chroma_support_db")
COLLECTION_NAME = "customer_support_rag"
BATCH_SIZE = 100
OLLAMA_HOST = os.environ.get("OLLAMA_HOST", "http://localhost:11434")

# =========================
# LOAD DATA
# =========================
print("Loading dataset...")
df = pd.read_csv(CSV_FILE)

print("Rows loaded:", len(df))

# =========================
# EMBEDDING MODEL
# =========================
print("Loading embedding model...")
embeddings = OllamaEmbeddings(model="mxbai-embed-large", base_url=OLLAMA_HOST)

# =========================
# VECTOR STORE
# =========================
try:
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=DB_LOCATION,
        embedding_function=embeddings
    )
    existing_count = vector_store._collection.count()
    print("Existing documents in DB:", existing_count)
except Exception as e:
    print("Could not connect to Ollama/Chroma:", e)
    vector_store = None
    existing_count = 0

# =========================
# PREPARE DOCUMENTS
# =========================
print("Preparing documents...")

documents = []
ids = []

for i, row in df.iterrows():
    text = str(row["clean_text"]).strip()

    if not text:
        continue

    doc = Document(
        page_content=text,  # ✅ tweet text directly
        metadata={
            "author_id": str(row.get("author_id", "")),
            "created_at": str(row.get("created_at", "")),
        },
        id=str(i)
    )

    documents.append(doc)
    ids.append(str(i))

print("Documents prepared:", len(documents))

# =========================
# INGEST (ONLY IF EMPTY)
# =========================
if vector_store is None:
    print("Skipping ingestion: no vector store available.")
elif existing_count == 0:
    print("Ingesting documents into Chroma...")

    for i in range(0, len(documents), BATCH_SIZE):
        batch_docs = documents[i:i + BATCH_SIZE]
        batch_ids = ids[i:i + BATCH_SIZE]

        vector_store.add_documents(
            documents=batch_docs,
            ids=batch_ids
        )

        print(f"Inserted documents {i} to {i + len(batch_docs)}")

    print("Final document count:", vector_store._collection.count())
else:
    print("Using existing embeddings. No re-ingestion needed.")

# =========================
# RETRIEVER
# =========================
if vector_store is not None:
    retriever = vector_store.as_retriever(search_kwargs={"k": 4})
else:
    retriever = None

print("Support RAG pipeline ready!")
