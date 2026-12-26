# Production Improvements

## Task 1 — Intelligent Maintenance Agent

1. Add authentication, role-based access, and user/plant/asset identifiers.
2. Integrate asset master data, work orders, equipment history, and approved telemetry.
3. Use a labelled evaluation dataset to measure category/priority precision, recall, and confusion patterns.
4. Add human review and explicit escalation for high-risk or uncertain classifications.
5. Add idempotency, retry/backoff, API timeouts, rate-limit handling, and structured error reporting for Gemini.
6. Replace local SQLite with a managed relational database when concurrency, availability, and backup requirements justify it.
7. Add audit trails, retention policies, encryption, secrets management, metrics, tracing, and operational alerts.

## Task 4 — Maintenance Helpdesk RAG

1. Support controlled document ingestion (PDF/DOCX/HTML), OCR where required, document versions, owners, approval status, and access permissions.
2. Add metadata-aware retrieval, hybrid keyword/vector search, and a reranker; tune chunking and thresholds with a representative evaluation set.
3. Evaluate retrieval recall/precision and grounded-answer quality; include abstention and citation correctness tests.
4. Add prompt-injection-resistant ingestion, document trust boundaries, output validation, and safety escalation.
5. Add authentication, per-site access filters, audit logging, retention controls, and observability.
6. Manage Ollama/model versions, health checks, concurrency, resource limits, and fallback behaviour.
7. Add backups, deployment automation, load testing, and a controlled document update/re-index pipeline.

## Shared operational controls

- Treat both applications as decision-support prototypes, not replacements for authorised maintenance procedures.
- Establish a human approval path for safety-critical recommendations.
- Version code, prompts, models, embedding models, source documents, and evaluation datasets.
