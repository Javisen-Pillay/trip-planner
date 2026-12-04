from datetime import date, timedelta
from unittest.mock import patch

import pytest

from app.rag.retriever import (
    format_retrieved_context,
    retrieve_travel_knowledge,
)
from app.rag.vector_store import (
    initialize_collection,
    search_documents,
    store_documents,
)
from app.schemas.trip import TripRequest


@pytest.fixture
def sample_trip():

    return TripRequest(
        destination="Paris, France",
        departureCity="Ottawa, Canada",
        startDate=date.today() + timedelta(days=30),
        endDate=date.today() + timedelta(days=32),
        budget=3500,
        travelers=1,
        interests=["Culture", "History"],
    )


def test_retrieve_travel_knowledge(sample_trip):

    documents = [
        {
            "id": 1,
            "title": "Museums in Paris",
            "content": "Example travel context.",
            "score": 0.85,
        }
    ]

    with (
        patch(
            "app.rag.retriever.embed_query",
            return_value=[0.1] * 384,
        ),
        patch(
            "app.rag.retriever.search_documents",
            return_value=documents,
        ) as mock_search,
    ):
        result = retrieve_travel_knowledge(sample_trip)

        assert len(result) == 1

        assert result[0]["title"] == ("Museums in Paris")

        assert mock_search.call_args.kwargs["destination"] == "paris"


def test_retrieval_failure(sample_trip):

    with patch(
        "app.rag.retriever.embed_query",
        side_effect=RuntimeError("Model unavailable"),
    ):
        result = retrieve_travel_knowledge(sample_trip)

        assert result == []


def test_format_retrieved_context():

    documents = [
        {
            "title": "Historic Paris",
            "category": "history",
            "content": "Explore historic areas.",
            "source": "TripPlanner",
        }
    ]

    result = format_retrieved_context(documents)

    assert "Historic Paris" in result
    assert "Explore historic areas." in result
    assert "TripPlanner" in result


def test_empty_retrieved_context():

    result = format_retrieved_context([])

    assert result == ("No relevant knowledge base documents.")


def test_initialize_collection():

    with patch("app.rag.vector_store.get_qdrant_client") as mock_client:
        client = mock_client.return_value

        client.collection_exists.return_value = False

        initialize_collection()

        client.create_collection.assert_called_once()


def test_existing_collection():

    with patch("app.rag.vector_store.get_qdrant_client") as mock_client:
        client = mock_client.return_value

        client.collection_exists.return_value = True

        initialize_collection()

        client.create_collection.assert_not_called()


def test_store_documents():

    documents = [
        {
            "id": 1,
            "title": "Paris",
        }
    ]

    vectors = [[0.1] * 384]

    with patch("app.rag.vector_store.get_qdrant_client") as mock_client:
        store_documents(documents, vectors)

        mock_client.return_value.upsert.assert_called_once()


def test_mismatched_vectors():

    with pytest.raises(ValueError):
        store_documents(
            [{"id": 1}],
            [],
        )


def test_search_documents():

    with patch("app.rag.vector_store.get_qdrant_client") as mock_client:
        client = mock_client.return_value

        point = client.query_points.return_value.points

        point_item = point.__class__()

        point_item.score = 0.85
        point_item.payload = {
            "id": 1,
            "title": "Paris",
        }

        client.query_points.return_value.points = [point_item]

        result = search_documents(
            query_vector=[0.1] * 384,
            destination="paris",
        )

        assert len(result) == 1
        assert result[0]["score"] == 0.85
        assert result[0]["title"] == "Paris"
