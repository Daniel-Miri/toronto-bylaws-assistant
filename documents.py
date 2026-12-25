from pathlib import Path


# Loads all .txt files from a folder into a list of dictionaries containing each file's name and text.
def load_documents(folder: str = "documents") -> list[dict[str, str]]:
    docs_dir = Path(folder)
    if not docs_dir.exists():
        raise FileNotFoundError(f"Documents folder not found: {docs_dir.resolve()}")

    docs: list[dict[str, str]] = []
    for path in sorted(docs_dir.glob("*.txt")):
        docs.append({
            "name": path.name,
            "text": path.read_text(encoding="utf-8"),
        })
    return docs


if __name__ == "__main__":
    documents = load_documents()

    # Check 1: Expected number of documents loaded
    assert len(documents) == 3, f"Expected 3 documents, got {len(documents)}"

    # Check 2: No document comes back empty
    for doc in documents:
        assert doc["text"].strip(), f"Document {doc['name']} is empty"

    print(f"Loaded {len(documents)} documents successfully.")