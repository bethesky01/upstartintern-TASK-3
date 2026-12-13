import streamlit as st

from src.document_loader import load_document
from src.embeddings import load_embedding_model
from src.qa_engine import answer_question
from src.text_chunker import chunk_documents
from src.vector_store import create_vector_store


st.set_page_config(
    page_title="DocuMind AI",
    page_icon=":books:",
    layout="wide",
)

st.title("DocuMind AI")
st.subheader("Ask questions from your own documents")
st.write(
    "Upload PDF and TXT files, ask questions, "
    "and receive answers with source citations."
)


@st.cache_resource
def get_embedding_model():
    return load_embedding_model()


with st.spinner("Loading embedding model..."):
    embedding_model = get_embedding_model()

uploaded_files = st.file_uploader(
    "Upload your documents",
    type=["pdf", "txt"],
    accept_multiple_files=True,
)

if st.button("Index Documents", type="primary"):
    if not uploaded_files:
        st.warning("Please upload at least one document.")
    else:
        all_documents = []
        try:
            with st.spinner("Extracting and processing documents..."):
                for uploaded_file in uploaded_files:
                    documents = load_document(
                        file_bytes=uploaded_file.getvalue(),
                        filename=uploaded_file.name,
                    )
                    all_documents.extend(documents)

                chunks = chunk_documents(
                    documents=all_documents,
                    chunk_size=800,
                    overlap=150,
                )
                vector_store = create_vector_store(
                    model=embedding_model,
                    chunks=chunks,
                )

            st.session_state["vector_store"] = vector_store
            st.session_state["indexed_files"] = [
                uploaded_file.name for uploaded_file in uploaded_files
            ]
            st.session_state["chunk_count"] = len(chunks)
            st.success("Documents indexed successfully!")
            st.info(
                f"Processed {len(all_documents)} document pages "
                f"into {len(chunks)} chunks."
            )
        except Exception as error:
            st.error(f"Error processing documents: {error}")

if "vector_store" in st.session_state:
    st.divider()
    st.subheader("Indexed Documents")
    for filename in st.session_state["indexed_files"]:
        st.write(f"- {filename}")
    st.caption(f"Total chunks: {st.session_state['chunk_count']}")

    st.divider()
    st.subheader("Ask a Question")
    question = st.text_input(
        "Enter your question",
        placeholder="What does the document say about Machine Learning?",
    )
    top_k = st.slider(
        "Number of passages to retrieve",
        min_value=1,
        max_value=5,
        value=3,
    )

    if st.button("Get Answer"):
        if not question.strip():
            st.warning("Please enter a question.")
        else:
            try:
                with st.spinner("Searching documents and generating answer..."):
                    result = answer_question(
                        model=embedding_model,
                        vector_store=st.session_state["vector_store"],
                        question=question,
                        top_k=top_k,
                    )

                st.subheader("Answer")
                st.markdown(result["answer"])
                st.divider()
                st.subheader("Retrieved Sources")

                if result["sources"]:
                    for index, source in enumerate(result["sources"], start=1):
                        with st.expander(
                            f"Source {index}: "
                            f"{source['source']} | "
                            f"Page {source['page']} | "
                            f"Chunk {source['chunk_id']}"
                        ):
                            st.write(source["text"])
                            st.caption(
                                "Similarity score: "
                                f"{source['similarity']:.4f}"
                            )
                else:
                    st.info(
                        "No relevant passages were retrieved. "
                        "The answer cannot be supported by the documents."
                    )
            except Exception as error:
                st.error(f"Error: {error}")

st.divider()
st.caption(
    "DocuMind AI | Document-Based Question Answering "
    "using Retrieval-Augmented Generation (RAG)"
)
