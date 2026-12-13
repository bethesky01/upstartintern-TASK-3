import os

import requests

from src.vector_store import retrieve_documents


OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")
RELEVANCE_THRESHOLD = 0.35


def answer_question(
    model,
    vector_store: dict,
    question: str,
    top_k: int = 3,
) -> dict:
    """
    Answer a question using retrieved document passages.

    Returns the answer and its supporting sources.
    """
    retrieved_chunks = retrieve_documents(
        model=model,
        vector_store=vector_store,
        question=question,
        top_k=top_k,
    )

    relevant_chunks = [
        chunk
        for chunk in retrieved_chunks
        if chunk["similarity"] >= RELEVANCE_THRESHOLD
    ]

    if not relevant_chunks:
        return {
            "answer": "The answer is not found in the provided documents.",
            "sources": [],
        }

    context_parts = []
    for chunk in relevant_chunks:
        source_label = (
            f"[Source: {chunk['source']}, "
            f"Page: {chunk['page']}, "
            f"Chunk: {chunk['chunk_id']}]"
        )
        context_parts.append(f"{source_label}\n{chunk['text']}")

    context = "\n\n".join(context_parts)
    prompt = f"""
You are a document-based question answering assistant.

Answer the user's question using ONLY the provided context.

STRICT RULES:
1. Do not use your own knowledge.
2. Do not invent facts.
3. If the context does not contain the answer, say:
   "The answer is not found in the provided documents."
4. Cite your claims using the exact source labels given in the context.
5. If possible, answer clearly and concisely.
6. Do not create fake citations.

CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
                "options": {"temperature": 0},
            },
            timeout=180,
        )
        response.raise_for_status()
        result = response.json()
        answer = result.get("response", "").strip()
    except requests.exceptions.ConnectionError as error:
        raise RuntimeError(
            "Ollama is not running. Start Ollama and try again."
        ) from error
    except requests.exceptions.Timeout as error:
        raise RuntimeError(
            "The AI model took too long to respond. Try again."
        ) from error
    except requests.exceptions.RequestException as error:
        raise RuntimeError(f"Failed to generate answer: {error}") from error

    if not answer:
        answer = "The answer is not found in the provided documents."

    return {"answer": answer, "sources": relevant_chunks}
