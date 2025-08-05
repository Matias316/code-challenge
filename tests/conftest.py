import pytest
from fastapi.testclient import TestClient

from codechallenge.main import app
from codechallenge.core.db import Base, engine, SessionLocal

@pytest.fixture(scope="session")
def db_engine():
    Base.metadata.create_all(bind=engine)
    yield engine
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def db_session(db_engine):
    connection = db_engine.connect()
    transaction = connection.begin()
    session = SessionLocal(bind=connection)

    yield session  # Provide the session to the test

    session.close()
    transaction.rollback()
    connection.close()

@pytest.fixture
def test_client(db_session):
    client = TestClient(app)
    return client
