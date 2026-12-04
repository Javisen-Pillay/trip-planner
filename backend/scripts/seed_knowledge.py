import json
from pathlib import Path

from app.rag.embeddings import embed_documents
from app.rag.vector_store import (
    initialize_collection,
    store_documents,
)

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "travel_knowledge.json"


def main() -> None:

    documents = json.loads(DATA_PATH.read_text(encoding="utf-8"))

    print(f"Loaded {len(documents)} documents")

    initialize_collection()

    texts = [
        (
            f"Destination: {document['destination']}\n"
            f"Category: {document['category']}\n"
            f"Title: {document['title']}\n"
            f"{document['content']}"
        )
        for document in documents
    ]

    print("Generating embeddings...")

    vectors = embed_documents(texts)

    print(f"Generated {len(vectors)} embeddings")

    store_documents(documents, vectors)

    print("Knowledge base seeded successfully.")


if __name__ == "__main__":
    main()
