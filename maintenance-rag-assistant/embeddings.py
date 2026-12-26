from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

_MODEL_NAME = "all-MiniLM-L6-v2"

def get_embedding_function():
    # The same embedding function is used for indexing and querying.
    return SentenceTransformerEmbeddingFunction(model_name=_MODEL_NAME)
