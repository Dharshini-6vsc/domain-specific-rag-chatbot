from pypdf import PdfReader
from langchain_core.documents import Document


def load_pdf_documents(uploaded_files):
    """Extract page-level text while retaining source filename and 1-based page number."""
    documents = []
    for uploaded_file in uploaded_files:
        reader = PdfReader(uploaded_file)
        for page_number, page in enumerate(reader.pages, start=1):
            text = (page.extract_text() or "").strip()
            if text:
                documents.append(Document(
                    page_content=text,
                    metadata={"source": uploaded_file.name, "page": page_number}
                ))
    return documents
