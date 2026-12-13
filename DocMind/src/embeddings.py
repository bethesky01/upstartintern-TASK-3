from sentence_transformers import SentenceTransformer  # type: ignore[import-unresolved]
import numpy as np


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def load_embedding_model():
    """Load the embedding model."""
    return SentenceTransformer(MODEL_NAME)


def generate_embeddings(
    model: SentenceTransformer,
    texts: list[str],
) -> np.ndarray:
    """Generate normalized embeddings for the given texts."""
    if not texts:
        raise ValueError("Cannot generate embeddings for empty text.")

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False,
    )
    return embeddings.astype(np.float32)
