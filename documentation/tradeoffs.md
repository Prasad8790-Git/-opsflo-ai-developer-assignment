# Trade-offs

## Task 1

- **Gemini with rules fallback:** structured LLM output can interpret varied wording better than keywords, while the fallback allows a no-key demo. The trade-off is dependence on an external API when enabled and lower linguistic coverage in rules mode.
- **Pydantic validation:** rejects labels outside the contract before persistence; it does not prove the classification is factually correct.
- **SQLite:** simple, embedded, and easy to inspect. It is not intended here for concurrent multi-user production workloads.
- **Keyword priority rules:** transparent and deterministic, but can miss context, negation, and uncommon wording.

## Task 4

- **Local Ollama:** avoids a hosted LLM API for generation and keeps prompts local, but requires installation, model storage, RAM/compute, and a running service.
- **Sentence Transformers MiniLM:** compact local embeddings are easy to run, but may be less effective than domain-tuned embeddings on specialised maintenance language.
- **ChromaDB local persistence:** simple for a prototype; a managed vector database may be preferable for multi-user deployment, scaling, and operations.
- **Character chunks (500 with 50 overlap):** simple and reproducible; semantic or token-aware chunking may preserve document structure better.
- **Top 4 and cosine distance <= 0.55:** controls context size and filters weak matches, but the threshold requires evaluation against representative queries.
- **Prompt-only grounding:** reduces unsupported answers but cannot guarantee correctness; retrieval evaluation, answer validation, and human review remain important.
