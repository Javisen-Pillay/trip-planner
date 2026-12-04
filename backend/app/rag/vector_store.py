from functools import lru_cache

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    FieldCondition,
    Filter,
    MatchValue,
    PointStruct,
    VectorParams,
)

from app.core.config import settings
from app.rag.embeddings import EMBEDDING_DIMENSION


@lru_cache(maxsize=1)
def get_qdrant_client() -> QdrantClient:
    return QdrantClient(
        url=settings.QDRANT_URL,
        api_key=settings.QDRANT_API_KEY or None,
        timeout=10,
    )


def initialize_collection() -> None:
    client = get_qdrant_client()

    if not client.collection_exists(settings.QDRANT_COLLECTION):
        client.create_collection(
            collection_name=settings.QDRANT_COLLECTION,
            vectors_config=VectorParams(
                size=EMBEDDING_DIMENSION,
                distance=Distance.COSINE,
            ),
        )


def store_documents(
    documents: list[dict],
    vectors: list[list[float]],
) -> None:

    if len(documents) != len(vectors):
        raise ValueError("Document and vector counts must match.")

    client = get_qdrant_client()

    points = [
        PointStruct(
            id=document["id"],
            vector=vector,
            payload=document,
        )
        for document, vector in zip(
            documents,
            vectors,
            strict=True,
        )
    ]

    client.upsert(
        collection_name=settings.QDRANT_COLLECTION,
        points=points,
        wait=True,
    )


def search_documents(
    query_vector: list[float],
    limit: int = 3,
    destination: str | None = None,
) -> list[dict]:

    client = get_qdrant_client()

    query_filter = None

    if destination:
        query_filter = Filter(
            should=[
                FieldCondition(
                    key="destination",
                    match=MatchValue(value=destination.casefold()),
                ),
                FieldCondition(
                    key="destination",
                    match=MatchValue(value="general"),
                ),
            ]
        )

    result = client.query_points(
        collection_name=settings.QDRANT_COLLECTION,
        query=query_vector,
        query_filter=query_filter,
        limit=limit,
        with_payload=True,
        score_threshold=0.35,
    )

    return [
        {
            **(point.payload or {}),
            "score": round(point.score, 4),
        }
        for point in result.points
    ]
