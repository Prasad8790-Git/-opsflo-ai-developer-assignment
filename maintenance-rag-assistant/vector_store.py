from pathlib import Path
import chromadb

DB_DIR = Path(__file__).parent / "vector_db"
COLLECTION_NAME = "maintenance_knowledge"

def get_vector_store(embedding_function):
    client = chromadb.PersistentClient(path=str(DB_DIR))
    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=embedding_function,
        metadata={"hnsw:space": "cosine"}
    )

def index_documents(collection, chunks):
    """Replace the collection contents so removed/edited files don't leave stale chunks."""
    existing = collection.get()
    if existing and existing.get("ids"):
        collection.delete(ids=existing["ids"])

    if not chunks:
        return
    ids = [f"chunk-{i}" for i in range(len(chunks))]
    collection.add(
        ids=ids,
        documents=[item["text"] for item in chunks],
        metadatas=[item["metadata"] for item in chunks]
    )
