
from src.document_loader import load_document
from src.text_chunker import chunk_documents
from src.embeddings import load_embedding_model
from src.vector_store import create_vector_store, retrieve_documents

with open("sample.txt", "rb") as file:
    file_bytes = file.read()

documents = load_document(file_bytes, "sample.txt")
print("\nDOCUMENTS:", len(documents))
print("EXTRACTED TEXT:", documents[0]["text"])

chunks = chunk_documents(documents, chunk_size=800, overlap=150)
print("\nTOTAL CHUNKS:", len(chunks))

model = load_embedding_model()
vector_store = create_vector_store(model, chunks)

print("\nEMBEDDING SHAPE:", vector_store["embeddings"].shape)

results = retrieve_documents(
    model, vector_store, "What is RAG?", top_k=3
)

print("\nRETRIEVAL RESULTS:")
for result in results:
    print("Similarity:", round(result["similarity"], 4))
    print("Text:", result["text"])
