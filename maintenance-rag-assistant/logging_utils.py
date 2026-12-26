from pathlib import Path
from datetime import datetime, timezone
import json

LOG_FILE = Path(__file__).parent / "logs" / "retrieval_logs.jsonl"

def log_interaction(question, chunks, answer):
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "query": question,
        "retrieved_chunks": chunks,
        "answer": answer
    }
    with LOG_FILE.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")
