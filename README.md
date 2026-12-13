# DocuMind AI 📚

### Document-Based Question Answering using Retrieval-Augmented Generation (RAG)

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red.svg)](https://streamlit.io/)
[![RAG](https://img.shields.io/badge/AI-RAG-purple.svg)](https://en.wikipedia.org/wiki/Retrieval-augmented_generation)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**DocuMind AI** is an intelligent document-based question-answering application that allows users to upload their own PDF and TXT documents and ask questions in natural language.

Powered by Retrieval-Augmented Generation (RAG), the application retrieves relevant information from uploaded documents and generates context-aware answers with source references, helping users find information without relying solely on an AI model's internal knowledge.

## 🚀 Live Demo

**Try DocuMind AI:** [text](http://localhost:8501/)

## 📄 Project Output

Explore the generated project output in PDF format.

📥 **[View / Download DocuMind AI Output (PDF)](output/Output.pdf)**

## ✨ Features

- **Document Upload:** Upload PDF and TXT files.
- **Text Extraction:** Extract readable text from uploaded documents.
- **Text Chunking:** Divide documents into smaller passages for efficient retrieval.
- **Semantic Search:** Generate embeddings using Sentence Transformers.
- **Vector Similarity Search:** Retrieve relevant passages using NumPy cosine similarity.
- **AI-Powered Answers:** Generate answers using the locally running Ollama LLM.
- **Source References:** Display retrieved passages with filenames, page numbers, and chunk IDs.
- **Grounded Responses:** Return a fallback message when no sufficiently relevant passage is retrieved.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web interface |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| NumPy | Vector similarity calculations |
| Ollama | Local LLM inference |
| Llama 3.2 | Answer generation |

## 🧠 How It Works

DocuMind AI follows a Retrieval-Augmented Generation pipeline.

```text
        Document Upload
          (PDF / TXT)
               |
               v
        Text Extraction
               |
               v
         Text Chunking
               |
               v
       Embedding Generation
      (all-MiniLM-L6-v2)
               |
               v
         Vector Storage
               |
               v
       User Asks a Question
               |
               v
       Question Embedding
               |
               v
        Similarity Search
               |
               v
      Relevant Passages
               |
               v
       Ollama (Llama 3.2)
               |
               v
       Grounded Answer
       + Source References
```

### Retrieval Process

1. Users upload their documents.
2. The application extracts text from the uploaded files.
3. Extracted text is divided into smaller chunks.
4. Sentence Transformer converts each chunk into a numerical embedding.
5. Embeddings are stored in an in-memory vector store.
6. When a question is submitted, it is converted into an embedding.
7. NumPy similarity search identifies the most relevant passages.
8. Retrieved passages are provided to the LLM as context.
9. The model generates an answer based on the retrieved information.

## 📂 Project Structure

```text
DocuMind-AI/
│
├── src/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── qa_engine.py
│   ├── text_chunker.py
│   └── vector_store.py
│
├── app.py
├── test_retrieval.py
├── sample.txt
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or higher
- Git
- Ollama

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/DocuMind-AI.git
cd DocuMind-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and Configure Ollama

Download Ollama:

https://ollama.com/download

Pull the Llama 3.2 model:

```bash
ollama pull llama3.2
```

Make sure Ollama is running locally before using the application.

### 5. Run the Application

```bash
python -m streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 🧪 Testing

A retrieval diagnostic script is included to test document extraction, chunking, embedding generation, and semantic retrieval.

Run:

```bash
python test_retrieval.py
```

## 🔍 Example Use Cases

- Ask questions about study notes and educational materials.
- Retrieve information from technical documentation.
- Search information in PDF reports.
- Understand lengthy documents through natural-language questions.
- Explore document-based knowledge without manually searching every page.

## 🔮 Future Improvements

- Support for DOCX and additional document formats.
- Persistent vector database integration.
- Improved chunking and retrieval strategies.
- Conversation history and multi-turn question answering.
- Better document management and indexing.
- Deployment with cloud-based model inference.

## ⚠️ Current Limitations

- Supports PDF and TXT uploads.
- Uses an in-memory vector store; documents must be indexed again after restarting the application.
- Requires Ollama and the Llama 3.2 model for local answer generation.
- Retrieval quality depends on document content, chunking, and similarity thresholds.
- Answers should be checked against their retrieved source passages.

⭐ If you find this project useful, consider giving the repository a star!

**DocuMind AI — Making your documents easier to understand, one question at a time.**

