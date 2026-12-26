def retrieve(collection, query, k=4):
    if collection.count() == 0:
        return []
    found = collection.query(query_texts=[query], n_results=min(k, collection.count()))
    results = []
    docs = found.get("documents", [[]])[0]
    metas = found.get("metadatas", [[]])[0]
    distances = found.get("distances", [[]])[0]
    for text, metadata, distance in zip(docs, metas, distances):
        results.append({
            "text": text,
            "source": metadata.get("source", "unknown document"),
            "chunk": metadata.get("chunk"),
            "distance": float(distance)
        })
    return results
