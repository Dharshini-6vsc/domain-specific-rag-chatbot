# Domain-Specific RAG Chatbot for PDF Question Answering

A Streamlit application that indexes text from uploaded PDFs, embeds passages with Sentence Transformers (`all-MiniLM-L6-v2`), stores vectors in FAISS, retrieves relevant passages, and shows source document/page metadata.

## Features
- Upload multiple PDF files (20 MB per file limit).
- Extract page text with PyPDF and preserve source/page metadata.
- Split text into overlapping chunks (850 characters; 120 overlap).
- Create sentence embeddings and a FAISS similarity index.
- Retrieve the four most relevant chunks for each question.
- Show source filename, page number, and passage snippets.
- Strict context-only answer prompt and unavailable-information fallback.
- Optional Groq LLM integration. Without a key, the app displays retrieved passages rather than fabricating an answer.
- Clear documents and chat.

## Requirements
- Python 3.10 or 3.11 recommended.
- Internet connection on first run to install packages and download the embedding model.
- Windows, macOS, or Linux. FAISS installation can vary by operating system; use a supported Python environment if installation fails.

## Run in VS Code (Windows)
1. Extract the ZIP file.
2. Open VS Code → **File → Open Folder** → select `domain_rag_chatbot`.
3. Open **Terminal → New Terminal**.
4. Create a virtual environment:
   ```powershell
   py -3.11 -m venv .venv
   ```
5. Activate it:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again. Alternatively use Command Prompt: `.venv\Scripts\activate.bat`.
6. Install dependencies:
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```
7. Start the app:
   ```powershell
   streamlit run app.py
   ```
8. A browser tab opens. Upload PDFs in the sidebar, click **Process documents**, then ask a question.

## Optional Groq integration
1. Obtain an API key from the Groq developer console.
2. Copy `.env.example` to `.env`.
3. Put your key after `GROQ_API_KEY=` in `.env`.
4. Restart Streamlit. Never share the key or commit `.env` to GitHub.

The app still works without a Groq key: it returns retrieved document passages and their sources. This is a safe fallback, not an LLM-generated paraphrase.

## Project structure
```text
domain_rag_chatbot/
├── app.py                 # Streamlit user interface
├── document_loader.py     # PDF extraction and page metadata
├── vector_store.py        # Chunking, embeddings, FAISS index
├── rag_pipeline.py        # Retrieval and grounded answer generation
├── prompt.py              # Guardrail prompt
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── architecture.md
├── project_report_template.md
├── documents/             # Sample PDF for testing
├── tests/test_questions.csv
└── assets/
```

## Test plan
Use the supplied `tests/test_questions.csv` as a starter evaluation sheet. Upload `documents/sample_company_handbook.pdf` and check both questions whose answers appear in the PDF and questions whose answers are absent. Record the retrieved source/page, correctness, groundedness, refusal quality, and response time.

## Limitations and responsible use
- Scanned/image-only PDFs may not contain extractable text; OCR is a possible extension.
- Retrieval quality depends on document quality, chunk size, and the embedding model.
- LLM answers can still be wrong; verify important information against the cited page.
- Do not upload confidential files without permission.
- Keep API keys out of source code and GitHub.
- The app limits PDF type and size and treats document text as untrusted context.

## Deployment
For Streamlit Community Cloud: push the project to GitHub, create a new app at Streamlit Community Cloud, select the repository and `app.py`, and deploy. Add `GROQ_API_KEY` under the app's **Settings → Secrets** if using Groq. Do not upload `.env`. Check current platform limits before deploying because embedding models and FAISS can require substantial build memory and startup time.
