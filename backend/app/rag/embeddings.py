from functools import lru_cache

from fastembed import TextEmbedding

from app.core.config import settings

EMBEDDING_DIMENSION = 384


@lru_cache(maxsize=1)
def get_embedding_model() -> TextEmbedding:
    return TextEmbedding(
        model_name=settings.EMBEDDING_MODEL,
        threads=2,
    )


def embed_documents(
    documents: list[str],
) -> list[list[float]]:

    model = get_embedding_model()

    embeddings = model.embed(documents)

    return [vector.tolist() for vector in embeddings]


def embed_query(query: str) -> list[float]:

    model = get_embedding_model()

    embeddings = model.query_embed(query)

    return next(iter(embeddings)).tolist()
