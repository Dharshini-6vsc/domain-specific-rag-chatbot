# PROJECT REPORT
## Domain-Specific RAG Chatbot for PDF Question Answering

### Abstract
This project develops a document question-answering chatbot using Retrieval-Augmented Generation (RAG). Users upload PDF documents and ask questions in natural language. The system extracts page-wise text, splits it into overlapping chunks, converts the chunks into embeddings using the Sentence Transformers model all-MiniLM-L6-v2, and stores the vectors in FAISS. For each question, the system retrieves relevant passages and uses an optional language model to produce a context-grounded response. The interface displays source document names and page numbers. A fallback is provided when an answer cannot be generated from the retrieved context.

### 1. Introduction
Large PDF documents can be difficult to search manually. This application makes document information easier to access through natural-language questions and source-aware retrieval.

### 2. Problem Statement
Users may need to search many pages to locate a specific fact. The project provides a chatbot that retrieves relevant passages from uploaded PDFs and presents answers with source references.

### 3. Objectives
- Extract text from uploaded PDF files while preserving page metadata.
- Split extracted text into manageable overlapping chunks.
- Generate embeddings and index them using FAISS.
- Retrieve relevant passages for user questions.
- Provide context-grounded answers and source details.
- Refuse to invent information that is not present in the documents.

### 4. Tools and Technologies
Python, PyPDF, LangChain text splitters, Sentence Transformers (all-MiniLM-L6-v2), FAISS, Streamlit, python-dotenv and optional Groq API.

### 5. System Architecture
Refer to `architecture.md` for the workflow diagram and data flow.

### 6. Modules
1. Document Upload and Validation
2. Page-wise Text Extraction
3. Text Chunking
4. Embedding Generation and FAISS Vector Store
5. Similarity-based Retrieval
6. Grounded Answer Generation
7. Streamlit Chat Interface

### 7. Implementation
Describe the implementation using the source files: `app.py`, `document_loader.py`, `vector_store.py`, `rag_pipeline.py` and `prompt.py`. Add screenshots from your own successful execution.

### 8. Testing and Evaluation
Use at least 15 questions from `tests/test_questions.csv`. For each test, record expected source, retrieved source/page, correctness, groundedness, refusal quality and response time. Do not fill results until you have actually run the application.

### 9. Results
Insert actual observations and screenshots after running the project. Include successful retrieval, source display and an unavailable-answer test.

### 10. Limitations and Future Enhancements
Current limitations include scanned PDFs without OCR and dependence on retrieval quality. Future work may include OCR, multiple document collections, conversation memory, user authentication, feedback buttons, FastAPI, Docker and a larger evaluation dataset.

### 11. Conclusion
The project demonstrates a complete basic RAG workflow for PDF question answering, from document extraction and embedding to similarity retrieval and source-aware responses. It reduces manual document searching while making answers traceable to their source pages.

### 12. References
- PyPDF documentation
- Streamlit documentation
- Sentence Transformers documentation
- FAISS documentation
- LangChain documentation
- Groq API documentation (if used)
