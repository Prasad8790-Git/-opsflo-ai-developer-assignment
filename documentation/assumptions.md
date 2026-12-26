# Assumptions

## Task 1 — Intelligent Maintenance Agent

- Input is a single free-text maintenance complaint; no asset master, telemetry, or work-order system is connected.
- Categories are limited to `Electrical`, `Mechanical`, `Sensor`, and `Unknown`; priorities are limited to `Low`, `Medium`, and `High`.
- Gemini is optional. Without `GEMINI_API_KEY`, classification uses the local keyword rules. When Gemini fails, rules fallback is enabled by default.
- The complaint text is the only basis for classification. The system cannot infer plant-specific criticality or actual equipment condition.
- SQLite is a local persistence target suitable for a single-user demonstration.

## Task 4 — Maintenance Helpdesk RAG

- The knowledge base consists only of the four included demonstration `.txt` documents.
- The included maintenance documents are sample training material, not approved manufacturer procedures or site policy.
- The assistant should answer only from retrieved excerpts and abstain when evidence is missing.
- Ollama is expected to be running locally at `http://localhost:11434`; the default model is `llama3.2`.
- The embedding model is downloaded/loaded locally by Sentence Transformers.
- Only plain-text `.txt` files are ingested. Documents are assumed to be UTF-8.
- A cosine-distance cutoff of `0.55` is a heuristic, not a calibrated confidence score.
