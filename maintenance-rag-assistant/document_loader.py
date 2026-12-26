from pathlib import Path

DOCUMENTS_DIR = Path(__file__).parent / "documents"

def load_documents():
    """Load plain-text knowledge files and retain their filenames as metadata."""
    loaded = []
    for path in sorted(DOCUMENTS_DIR.glob("*.txt")):
        text = path.read_text(encoding="utf-8").strip()
        if text:
            loaded.append({
                "text": text,
                "metadata": {"source": path.name, "path": str(path.relative_to(Path(__file__).parent))}
            })
    return loaded
