import os
from dotenv import load_dotenv
from vector_store import create_vector_store
from prompt import SYSTEM_PROMPT

load_dotenv()
FALLBACK = "I could not find this information in the uploaded documents."


class RAGPipeline:
    def __init__(self, vector_store):
        self.vector_store = vector_store
        self.retriever = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 4})

    def answer(self, question):
        docs = self.retriever.invoke(question)
        if not docs:
            return FALLBACK, []

        context = "\n\n".join(
            f"[Source: {d.metadata.get('source', 'Unknown')}, page {d.metadata.get('page', '?')}]\n{d.page_content}"
            for d in docs
        )
        answer = self._generate_with_groq(question, context)
        if not answer:
            # Safe no-key mode: display retrieved passages rather than fabricate a summary.
            answer = "I found these relevant passages in your uploaded documents:\n\n" + "\n\n".join(
                f"**{d.metadata.get('source', 'Unknown')} — page {d.metadata.get('page', '?')}**\n{d.page_content[:900]}"
                for d in docs[:3]
            )
        sources, seen = [], set()
        for d in docs:
            key = (d.metadata.get("source", "Unknown"), d.metadata.get("page", "?"))
            if key not in seen:
                seen.add(key)
                snippet = " ".join(d.page_content.split())
                sources.append({"source": key[0], "page": key[1], "snippet": snippet[:350] + ("…" if len(snippet) > 350 else "")})
        return answer, sources

    @staticmethod
    def _generate_with_groq(question, context):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            return None
        try:
            from groq import Groq
            client = Groq(api_key=api_key)
            response = client.chat.completions.create(
                model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
                temperature=0,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}
                ]
            )
            return response.choices[0].message.content.strip()
        except Exception:
            # Keep the application usable if the optional provider is unavailable.
            return None


def build_rag_chain(documents):
    store, _ = create_vector_store(documents)
    return RAGPipeline(store)
