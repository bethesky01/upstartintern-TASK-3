
import re


def chunk_documents(
    documents: list[dict],
    chunk_size: int = 800,
    overlap: int = 150,
) -> list[dict]:
    """
    Split documents into sentence-based chunks.
    Preserve source, page, and chunk metadata.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid overlap value.")

    chunks = []

    for document in documents:
        text = document["text"].strip()

        if not text:
            continue

        # Split text into individual sentences.
        sentences = re.split(r'(?<=[.!?])\s+|\n+', text)

        chunk_number = 1

        for sentence in sentences:
            sentence = sentence.strip()

            if not sentence:
                continue

            # Split unusually long sentences into smaller pieces.
            parts = [
                sentence[i:i + chunk_size].strip()
                for i in range(0, len(sentence), chunk_size)
            ]

            for part in parts:
                if part:
                    chunks.append({
                        "source": document["source"],
                        "page": document["page"],
                        "chunk_id": chunk_number,
                        "text": part,
                    })

                    chunk_number += 1

    return chunks
