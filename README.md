# OpsFlo AI Developer Assessment — Task 1 and Task 4

This repository contains two separate Python assessment implementations:

| Task | Project | Main technologies |
|---|---|---|
| Task 1 | Intelligent Maintenance Agent (Agentic AI + SQL) | Python, Gemini structured output (optional), rules fallback, Pydantic, SQLite |
| Task 4 | Maintenance Helpdesk (RAG) | Python, Sentence Transformers, ChromaDB, local Ollama |

## Repository structure

```text
opsflo-ai-developer-assignment/
├── task-1-maintenance-agent/
│   ├── main.py
│   ├── classifier.py
│   ├── models.py
│   ├── prompt.py
│   ├── database.py
│   ├── tests/
│   ├── sample_inputs/
│   ├── sample_outputs/
│   └── README.md
├── task-4-rag-assistant/
│   ├── main.py
│   ├── document_loader.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── llm_handler.py
│   ├── logger.py
│   ├── documents/
│   ├── sample_inputs/
│   ├── sample_outputs/
│   └── README.md
├── documentation/
│   ├── assumptions.md
│   ├── tradeoffs.md
│   ├── production_improvements.md
│   └── architecture.md
├── requirements.txt
└── .gitignore
```

## Quick start

Use Python 3.10 or newer. Each task can be installed and run independently.

### Task 1 — Intelligent Maintenance Agent

```bash
cd task-1-maintenance-agent
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
python main.py --complaint "The motor wiring is damaged and sparking."
python -m unittest discover -s tests -v
```

Gemini is optional. To enable it, copy `.env.example` to `.env` and set `GEMINI_API_KEY`. Without a key, the deterministic local rules fallback is used.

### Task 4 — Maintenance Helpdesk RAG

Install Ollama and pull the default model:

```bash
ollama pull llama3.2
cd task-4-rag-assistant
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
cp .env.example .env
python main.py --ingest
python main.py -q "Why is my conveyor belt vibrating?"
```

For interactive mode:

```bash
python main.py --chat
```

The Ollama service must be running locally. The first run also downloads the Sentence Transformers embedding model. See the Task 4 README for Windows and macOS/Linux setup details.

## Samples and validation

- Task 1 has four normal sample complaints, two classification edge cases, and an empty-input validation case. Sample output records are produced by the rules classifier and SQLite persistence.
- Task 4 has four normal questions and three grounding/abstention cases. Its sample output file contains excerpts copied from the supplied documents and illustrative expected answers. It is not represented as a live Ollama execution transcript.
- Run Task 1 tests from its folder using `python -m unittest discover -s tests -v`.
- Task 4 manual test cases are listed in `task-4-rag-assistant/TEST_CASES.md`.

## Documentation

See `documentation/architecture.md`, `documentation/assumptions.md`, `documentation/tradeoffs.md`, and `documentation/production_improvements.md`.

## Important limitations

Both tasks are educational prototypes. Task 1's classification is not safety-certified and does not inspect telemetry or asset criticality. Task 4's included documents are demonstration material, not manufacturer-approved procedures; its grounding prompt and retrieval filter cannot guarantee every generated answer is correct. Follow approved site procedures and qualified engineering judgement.

## GitHub submission checklist

1. Create a new GitHub repository (for example, `opsflo-ai-developer-assignment`).
2. Extract this project ZIP and open the repository root in a terminal.
3. Review the sample files and documentation; update your name/contact details only if the assessment requires them.
4. Confirm `.env`, `.venv`, Python caches, local SQLite data, ChromaDB index data, and generated logs are not staged.
5. Initialise Git, commit the project in meaningful steps, and push to your GitHub repository.

Example commands (run from the repository root):

```bash
git init
git add README.md requirements.txt .gitignore documentation task-1-maintenance-agent task-4-rag-assistant
git status
git commit -m "Add maintenance agent with validated SQL persistence"
git add .
git commit -m "Add grounded maintenance RAG assistant with local Ollama"
git branch -M main
git remote add origin https://github.com/<your-username>/opsflo-ai-developer-assignment.git
git push -u origin main
```

Replace `<your-username>` with your GitHub username. Do not commit secrets or claim a GitHub push until it has actually succeeded.
