# System Architecture

```mermaid
flowchart TD
    A[User uploads PDF files] --> B[Streamlit upload and validation]
    B --> C[PyPDF page-wise text extraction]
    C --> D[Text chunks with source and page metadata]
    D --> E[Sentence Transformers: all-MiniLM-L6-v2]
    E --> F[FAISS vector index]
    G[User question] --> H[Question embedding and similarity search]
    F --> H
    H --> I[Top 4 relevant chunks]
    I --> J[Grounded prompt and optional Groq LLM]
    J --> K[Answer or safe passage fallback]
    I --> L[Source filename and page]
    K --> M[Streamlit chat interface]
    L --> M
```

## Data flow
1. Streamlit validates PDF uploads and enforces a 20 MB per-file limit.
2. PyPDF extracts each page independently; blank pages are skipped and source/page metadata is retained.
3. Recursive character splitting creates 850-character chunks with 120-character overlap.
4. Sentence Transformers converts chunks into normalized vectors; FAISS stores and searches them.
5. The question retrieves the four most similar chunks.
6. If configured, Groq receives the retrieved context and a strict context-only system prompt. Otherwise, the app displays retrieved passages directly.
7. The UI displays the answer and source document/page information.
