import logging

from qdrant_client.http.exceptions import (
    ResponseHandlingException,
    UnexpectedResponse,
)

from app.rag.embeddings import embed_query
from app.rag.vector_store import search_documents
from app.schemas.trip import TripRequest

logger = logging.getLogger(__name__)


def retrieve_travel_knowledge(
    trip: TripRequest,
    limit: int = 3,
) -> list[dict]:

    destination = trip.destination.split(",", 1)[0].strip().casefold()

    query = (
        f"Travel itinerary for {trip.destination}. "
        f"Interests: {', '.join(trip.interests)}. "
        f"Budget: {trip.budget} CAD. "
        "Relevant attractions and travel advice."
    )

    try:
        query_vector = embed_query(query)

        return search_documents(
            query_vector=query_vector,
            limit=limit,
            destination=destination,
        )

    except (
        UnexpectedResponse,
        ResponseHandlingException,
        RuntimeError,
        ValueError,
        OSError,
    ) as exc:
        logger.warning(
            "RAG retrieval unavailable: %s",
            type(exc).__name__,
        )

        return []


def format_retrieved_context(
    documents: list[dict],
) -> str:

    if not documents:
        return "No relevant knowledge base documents."

    return "\n\n".join(
        (
            f"Title: {document.get('title', '')}\n"
            f"Category: {document.get('category', '')}\n"
            f"Content: {document.get('content', '')}\n"
            f"Source: {document.get('source', '')}"
        )
        for document in documents
    )
