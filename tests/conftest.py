import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from fastapi.testclient import TestClient

from src.main import app
from src.conn.database import Base, get_db
from src.models.address import Address


TEST_DATABASE_URL = "sqlite:///./test_address_book.db"

engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


@pytest.fixture(scope="session", autouse=True)
def create_test_tables():
    """
    Create all database tables once per test session
    and drop them after tests complete.
    """
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture()
def db_session():
    """
    Provide a transactional database session for each test.
    Rolls back changes after each test.
    """
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.rollback()
        db.close()


@pytest.fixture()
def client(db_session):
    """
    FastAPI test client that uses the test database session
    instead of the production database.
    """

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture()
def mock_address(db_session):
    """
    Insert a valid mock address into the test database.
    """
    address = Address(
        name="Mock Address",
        street="Test Street",
        city="Test City",
        latitude=18.5204,
        longitude=73.8567,
    )
    db_session.add(address)
    db_session.commit()
    db_session.refresh(address)
    return address
