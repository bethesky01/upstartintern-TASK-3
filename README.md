<CodeBlock language="markdown" editable>
# DocuMind AI

Document-Based Question Answering using RAG
DocuMind AI is a Python application that answers questions
from user-provided PDF and TXT documents.

It uses Retrieval-Augmented Generation (RAG) to retrieve
relevant passages and generate answers grounded in the
provided documents.
Features
- PDF and TXT document support
- Document text extraction
- Text chunking with overlap
- Sentence Transformer embeddings
- In-memory vector search using cosine similarity
- AI-based question answering using Ollama
- Retrieved passages displayed alongside answers
- Source citations with filename, page number, and chunk ID
- Honest response when the answer is not found
Tech Stack
- Python
- Streamlit
- PyMuPDF
- Sentence Transformers
- NumPy
- Ollama
- Llama 3.2
Project Structure
DocuMind-AI/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── src/
├── init.py
├── document_loader.py
├── text_chunker.py
├── embeddings.py
├── vector_store.py
└── qa_engine.py
Installation
1. Clone the repository
git clone https://github.com/YOUR_USERNAME/DocuMind-AI.git

cd DocuMind-AI
2. Create a virtual environment
python -m venv .venv
3. Activate the virtual environment
Windows PowerShell:

.venv\Scripts\Activate.ps1
4. Install dependencies
python -m pip install --upgrade pip

pip install -r requirements.txt
5. Install Ollama
Download Ollama from:

https://ollama.com/
6. Download the AI model
ollama pull llama3.2
7. Run the application
streamlit run app.py

The app will open in your browser.
How to Use
1. Upload PDF or TXT documents.
2. Click Index Documents.
3. Enter a question.
4. Click Get Answer.
5. View the answer and retrieved source passages.
How It Works
1. Documents are extracted into text.
2. Text is divided into overlapping chunks.
3. Each chunk is converted into an embedding.
4. The embeddings are stored in an in-memory vector store.
5. The question is embedded.
6. Relevant passages are retrieved using cosine similarity.
7. Ollama generates an answer using the retrieved context.
8. The application displays the answer and its sources.
Limitations
- The vector store is stored in memory.
- Documents must be indexed again after restarting the app.
- Scanned PDFs without selectable text are not supported.
- Retrieval uses a configurable similarity threshold.
- The LLM may still produce unsupported claims, so
  retrieved passages should be checked.
Author
Developed as an Artificial Intelligence and
Generative AI internship project.
</CodeBlock>