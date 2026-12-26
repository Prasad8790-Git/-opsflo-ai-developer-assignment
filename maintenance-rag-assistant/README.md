# Maintenance Helpdesk — Retrieval-Augmented Generation (RAG)

A small, locally runnable maintenance Q&A project. It searches a folder of maintenance notes, displays the exact excerpts it retrieved, and asks a local language model running through Ollama to answer using only those excerpts.

## What it does

1. Reads `.txt` files from `documents/`.
2. Splits each file into overlapping chunks (500 characters, 50-character overlap).
3. Embeds document chunks and questions with `sentence-transformers/all-MiniLM-L6-v2`.
4. Stores text, embeddings, and source metadata in a persistent ChromaDB collection.
5. Retrieves up to four relevant chunks for each question and filters them using a cosine-distance threshold of `0.55`.
6. Sends only the question and retrieved excerpts to a local Ollama model.
7. Displays the retrieved excerpts, source filenames, and distance values, then appends the query, evidence, distance values, and answer to `logs/retrieval_logs.jsonl`.

## Requirements

- Python 3.10 or newer
- Ollama installed locally: https://ollama.com/
- Internet access on first run to install Python packages and download the embedding and Ollama models

After the models are downloaded, embeddings and answer generation run locally. No OpenAI account or API key is required.

## Setup (Windows PowerShell)

Install Ollama from https://ollama.com/, then open PowerShell:

```powershell
cd maintenance-rag-assistant
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
ollama pull llama3.2
```

The Ollama desktop app normally starts the local service automatically. If it is not running, start it with:

```powershell
ollama serve
```

Build the vector index once:

```powershell
python main.py --ingest
```

Ask a question:

```powershell
python main.py -q "Why is my conveyor belt vibrating?"
```

Or start an interactive session:

```powershell
python main.py --chat
```

## Setup (macOS / Linux)

Install Ollama from https://ollama.com/, then run:

```bash
cd maintenance-rag-assistant
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
ollama pull llama3.2
```

Make sure the Ollama service is running. If needed, start it in a separate terminal:

```bash
ollama serve
```

Build the index and launch the assistant:

```bash
python main.py --ingest
python main.py -q "Why is my conveyor belt vibrating?"
```

For an interactive session, use `python main.py --chat`.

## Configuration

The `.env.example` file contains the default local Ollama settings:

```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
```

Change `OLLAMA_MODEL` if you have pulled a different model with Ollama. For example, after running `ollama pull mistral`, set `OLLAMA_MODEL=mistral`. Change `OLLAMA_BASE_URL` only if your Ollama service is listening at a different address.

## Adding or changing documents

Put plain-text `.txt` maintenance documents in `documents/`. Rebuild the index after adding, editing, or deleting files:

```bash
python main.py --rebuild
```

The existing ChromaDB collection is cleared and recreated during ingestion, so removed or changed chunks are not left behind.

## Try these questions

- Why is my conveyor belt vibrating?
- What should I inspect if the belt moves to one side?
- What should I do before repairing the conveyor?
- How should conveyor rollers be inspected?
- When should moving components be lubricated?
- What details should be entered in the maintenance log?
- What should happen if a safety-critical defect remains unresolved?
- How often should the conveyor be inspected?
- What is the motor's maximum safe operating temperature?
- Who invented the telephone?

The final questions are useful grounding checks. The sample documents do not provide every requested detail, so the assistant should say when the retrieved documents do not contain enough information rather than inventing an answer.

## Project structure

```text
maintenance-rag-assistant/
├── main.py
├── document_loader.py
├── chunking.py
├── embeddings.py
├── vector_store.py
├── retriever.py
├── llm_handler.py
├── logger.py
├── documents/
│   ├── maintenance_manual.txt
│   ├── machine_safety.txt
│   ├── troubleshooting.txt
│   └── preventive_maintenance.txt
├── vector_db/
├── logs/
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── TEST_CASES.md
```

## Design notes

- **Chunking:** 500 characters is a manageable starting size for the sample notes. A 50-character overlap helps preserve context around chunk boundaries. The splitter also prefers paragraph and sentence boundaries where possible.
- **Embeddings:** `all-MiniLM-L6-v2` runs locally and is used for both document chunks and user questions, keeping their vectors in the same embedding space.
- **Vector store:** ChromaDB persists locally in `vector_db/`, so the collection remains available after restarting the application.
- **Local LLM:** Ollama serves the selected model through its local HTTP API (by default `http://localhost:11434`). The default model is `llama3.2`; it can be changed in `.env`.
- **Retrieval:** the retriever requests up to four chunks and filters out results with cosine distance above `0.55`. Lower distance means a closer match; it is not a calibrated confidence percentage.
- **Grounding:** the prompt instructs the model to answer only from retrieved excerpts, cite source filenames, and abstain when evidence is missing. Prompting and retrieval filtering reduce unsupported answers but cannot guarantee perfect grounding.
- **Logs:** each interaction is appended as one JSON object per line in `logs/retrieval_logs.jsonl`, including the question, retrieved evidence, distance values, and answer.

## Limitations

This is an educational prototype, not a certified maintenance or safety system. The sample documents are demonstration material, not manufacturer-approved procedures. The project currently reads `.txt` files only. Ollama and the selected model must be installed and running locally. Always follow approved site procedures and manufacturer instructions. Verify operational decisions with qualified personnel.
