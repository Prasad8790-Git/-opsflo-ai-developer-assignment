def split_documents(documents, chunk_size=500, overlap=60):
    """Split text into overlapping character chunks, keeping source metadata."""
    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Use chunk_size > overlap >= 0.")
    chunks = []
    for document in documents:
        text = document["text"]
        start = 0
        while start < len(text):
            end = min(start + chunk_size, len(text))
            piece = text[start:end].strip()
            if piece:
                chunks.append({
                    "text": piece,
                    "metadata": {**document["metadata"], "chunk": len(chunks) + 1}
                })
            if end == len(text):
                break
            start = end - overlap
    return chunks
