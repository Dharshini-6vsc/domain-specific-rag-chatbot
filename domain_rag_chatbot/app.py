import streamlit as st
from document_loader import load_pdf_documents
from rag_pipeline import build_rag_chain

st.set_page_config(page_title="Domain-Specific RAG Chatbot", page_icon="📚", layout="wide")
st.title("📚 Domain-Specific RAG Chatbot")
st.caption("Ask questions about your PDFs and receive answers grounded in their content.")
st.info("Please verify answers before using them for legal, medical, financial, or other high-stakes decisions.")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "rag" not in st.session_state:
    st.session_state.rag = None
if "processed_names" not in st.session_state:
    st.session_state.processed_names = []

with st.sidebar:
    st.header("1. Upload documents")
    uploads = st.file_uploader("Choose PDF files", type=["pdf"], accept_multiple_files=True, help="Maximum 20 MB per PDF.")
    if uploads:
        st.write("**Selected files**")
        for f in uploads:
            st.write(f"• {f.name} ({f.size / 1024:.1f} KB)")
    if st.button("⚙️ Process documents", type="primary", use_container_width=True, disabled=not uploads):
        valid = [f for f in uploads if f.size <= 20 * 1024 * 1024]
        rejected = [f.name for f in uploads if f.size > 20 * 1024 * 1024]
        if rejected:
            st.error("Files over 20 MB were skipped: " + ", ".join(rejected))
        if valid:
            with st.spinner("Extracting text, creating embeddings and building the search index…"):
                try:
                    docs = load_pdf_documents(valid)
                    if not docs:
                        st.error("No readable text was found. The PDFs may be scanned; OCR is an optional extension.")
                    else:
                        st.session_state.rag = build_rag_chain(docs)
                        st.session_state.processed_names = [f.name for f in valid]
                        st.session_state.messages = []
                        st.success(f"Processed {len(valid)} PDF(s) into searchable passages.")
                except Exception as e:
                    st.error(f"Could not process the PDFs: {e}")
    st.divider()
    st.header("2. Settings")
    st.caption("Optional: add GROQ_API_KEY to a local .env file to enable LLM-generated answers. Without it, the app returns relevant extracted passages.")
    if st.session_state.processed_names:
        st.success("Documents ready")
        for name in st.session_state.processed_names:
            st.write(f"📄 {name}")
    if st.button("Clear documents and chat", use_container_width=True):
        st.session_state.rag = None
        st.session_state.processed_names = []
        st.session_state.messages = []
        st.rerun()

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("Sources"):
                for src in msg["sources"]:
                    st.markdown(f"**{src['source']} — page {src['page']}**")
                    st.caption(src["snippet"])

question = st.chat_input("Ask a question about your uploaded PDFs…", disabled=st.session_state.rag is None)
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)
    with st.chat_message("assistant"):
        with st.spinner("Searching your documents…"):
            try:
                answer, sources = st.session_state.rag.answer(question)
                st.markdown(answer)
                if sources:
                    with st.expander("Sources"):
                        for src in sources:
                            st.markdown(f"**{src['source']} — page {src['page']}**")
                            st.caption(src["snippet"])
                st.session_state.messages.append({"role": "assistant", "content": answer, "sources": sources})
            except Exception as e:
                st.error(f"An error occurred while answering: {e}")

if st.session_state.rag is None:
    st.markdown("### Get started\n1. Upload one or more text-based PDF files in the sidebar.\n2. Select **Process documents** and wait for indexing to finish.\n3. Ask a question in the chat box.\n4. Expand **Sources** to check the document and page used.")
