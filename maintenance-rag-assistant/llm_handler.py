import os
import requests
from dotenv import load_dotenv

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")

def generate_answer(question, retrieved_chunks):
    """Ask a local Ollama model to answer only from retrieved evidence."""
    context_parts = []
    for i, item in enumerate(retrieved_chunks, 1):
        context_parts.append(
            f"[Source {i}: {item['source']} | chunk {item.get('chunk')}]\n{item['text']}"
        )
    context = "\n\n".join(context_parts)

    prompt = f"""You are a practical industrial maintenance helpdesk assistant.

Use ONLY the supplied document excerpts to answer the question.
Do not use outside knowledge, assumptions, or common-sense additions.
If the excerpts do not contain enough information, say:
"The maintenance documents do not provide enough information to answer that."
You may give a short checklist when the evidence supports it.
Do not invent measurements, intervals, causes, tools, or safety steps.
Mention the source filename(s) that support the answer.

DOCUMENT EXCERPTS:
{context}

USER QUESTION:
{question}

ANSWER:"""

    response = requests.post(
        f"{OLLAMA_URL.rstrip('/')}/api/generate",
        json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False, "options": {"temperature": 0}},
        timeout=120
    )
    response.raise_for_status()
    return response.json().get("response", "").strip()
