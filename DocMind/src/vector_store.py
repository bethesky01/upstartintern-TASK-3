import numpy as np

from src.embeddings import generate_embeddings


def create_vector_store(model, chunks: list[dict]) -> dict:
    """Create an in-memory vector store."""
    if not chunks:
        raise ValueError("No chunks available for indexing.")

    texts = [chunk["text"] for chunk in chunks]
    embeddings = generate_embeddings(model, texts)
    return {"chunks": chunks, "embeddings": embeddings}


def retrieve_documents(
    model,
    vector_store: dict,
    question: str,
    top_k: int = 3,
) -> list[dict]:
    """Retrieve the most relevant document chunks."""
    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")
    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    question_embedding = generate_embeddings(model, [question])[0]
    document_embeddings = vector_store["embeddings"]
    similarities = np.dot(document_embeddings, question_embedding)
    top_indices = np.argsort(similarities)[::-1][:top_k]

    retrieved_chunks = []
    for index in top_indices:
        chunk = vector_store["chunks"][int(index)].copy()
        chunk["similarity"] = float(similarities[index])
        retrieved_chunks.append(chunk)

    return retrieved_chunks
