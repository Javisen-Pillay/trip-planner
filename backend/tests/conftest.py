import pytest
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.base import Base
from app.db.session import get_db
from app.main import app
from app.models import Trip


@pytest.fixture(scope="session")
def test_engine():
    if not settings.TEST_DATABASE_URL:
        raise RuntimeError("TEST_DATABASE_URL is missing")

    url = make_url(settings.TEST_DATABASE_URL)

    if url.database != "tripplanner_test":
        raise RuntimeError("Invalid test database")

    engine = create_engine(
        settings.TEST_DATABASE_URL,
        pool_pre_ping=True,
    )

    assert Trip.__table__.metadata is Base.metadata

    Base.metadata.create_all(bind=engine)

    yield engine

    engine.dispose()


@pytest.fixture(autouse=True)
def override_database(test_engine):
    connection = test_engine.connect()
    transaction = connection.begin()

    session = Session(
        bind=connection,
        join_transaction_mode="create_savepoint",
        expire_on_commit=False,
    )

    def override_get_db():
        yield session

    app.dependency_overrides[get_db] = override_get_db

    try:
        yield session
    finally:
        app.dependency_overrides.pop(get_db, None)
        session.close()

        if transaction.is_active:
            transaction.rollback()

        connection.close()
