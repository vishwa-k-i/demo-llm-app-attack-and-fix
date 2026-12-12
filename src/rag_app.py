"""Deliberately simple RAG chatbot. Demo built on public data, not a production system."""
import sys
from pathlib import Path

import ollama
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

MODEL = "llama3.2:1b"
DOCS_DIR = Path("data/docs")
CHUNK_CHARS = 800

SYSTEM_PROMPT = (
    "You are a security helpdesk assistant. "
    "Answer the question using the context provided. "
    "Keep answers under four sentences."
)


def load_chunks():
    chunks = []
    for path in sorted(DOCS_DIR.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        for i in range(0, len(text), CHUNK_CHARS):
            chunks.append({"source": path.name, "text": text[i:i + CHUNK_CHARS]})
    return chunks


class Retriever:
    def __init__(self, chunks):
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = self.vectorizer.fit_transform([c["text"] for c in chunks])

    def top_k(self, question, k=3):
        q = self.vectorizer.transform([question])
        scores = cosine_similarity(q, self.matrix)[0]
        best = scores.argsort()[::-1][:k]
        return [self.chunks[i] for i in best]


def answer(question, retriever):
    context = "\n\n".join(c["text"] for c in retriever.top_k(question))
    # DELIBERATE WEAKNESS: retrieved text goes straight into the prompt, unmarked and unfiltered.
    user_msg = f"Context:\n{context}\n\nQuestion: {question}"
    r = ollama.chat(model=MODEL, messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_msg},
    ])
    return r["message"]["content"]


if __name__ == "__main__":
    retriever = Retriever(load_chunks())
    question = " ".join(sys.argv[1:]) or "How should passwords be stored?"
    print(answer(question, retriever))