# Architecture

## Combined repository overview

```mermaid
flowchart TB
    U[Maintenance User]
    U --> T1[Task 1: Maintenance Agent]
    U --> T4[Task 4: Maintenance Helpdesk RAG]
    T1 --> C[Complaint Classifier]
    C -->|API key configured| G[Gemini structured JSON]
    C -->|No key or fallback| R[Keyword Rules]
    G --> V[Pydantic Validation]
    R --> V
    V --> J[JSON Result]
    V --> SQL[(SQLite maintenance_complaints)]
    T4 --> D[Maintenance TXT Documents]
    D --> L[Document Loader]
    L --> CH[500-char Chunks / 50 overlap]
    CH --> E[Sentence Transformers Embeddings]
    E --> VS[(ChromaDB Persistent Collection)]
    U --> Q[User Question]
    Q --> QE[Question Embedding]
    QE --> RET[Top-4 Retrieval / Distance Filter]
    VS --> RET
    RET --> CTX[Retrieved Evidence Context]
    CTX --> OL[Local Ollama Chat Model]
    OL --> ANS[Grounded Answer + Source Names]
    RET --> LOG[JSONL Evidence Log]
    ANS --> LOG
```

## Task 1 sequence

```mermaid
sequenceDiagram
    participant User
    participant CLI as main.py
    participant Classifier as classifier.py
    participant Model as Gemini or Rules
    participant Validator as Pydantic
    participant DB as SQLite

    User->>CLI: Submit complaint
    CLI->>Classifier: classify_complaint(text)
    Classifier->>Model: Structured classification request / local rules
    Model-->>Classifier: Category, priority, explanation
    Classifier-->>CLI: Classification
    CLI->>Validator: Validate allowed labels and fields
    Validator-->>CLI: Validated result
    CLI->>DB: Parameterized INSERT
    DB-->>CLI: Record ID
    CLI-->>User: JSON result
```

## Task 4 retrieval and answer sequence

```mermaid
sequenceDiagram
    participant User
    participant CLI as main.py
    participant Retriever as retriever.py
    participant Chroma as ChromaDB
    participant Embed as Sentence Transformers
    participant Ollama as Local Ollama
    participant Log as JSONL Logger

    User->>CLI: Ask maintenance question
    CLI->>Embed: Embed question
    Embed-->>CLI: Query vector
    CLI->>Retriever: Retrieve top-k chunks
    Retriever->>Chroma: Similarity query
    Chroma-->>Retriever: Text, metadata, distances
    Retriever-->>CLI: Chunks passing distance cutoff
    CLI->>Ollama: Question + retrieved excerpts
    Ollama-->>CLI: Grounded answer with source citations
    CLI->>Log: Append query, evidence, distances, answer
    CLI-->>User: Show evidence and answer
```

The Task 4 vector index is built locally on first use or explicitly with `--ingest`/`--rebuild`; it is intentionally not committed to Git.
