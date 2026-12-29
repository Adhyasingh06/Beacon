from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.database.session import engine, get_db
from app.main import app
from app.models.article import Article


@pytest.fixture
def db() -> Generator[Session, None, None]:
    connection = engine.connect()
    transaction = connection.begin()
    session = Session(bind=connection, join_transaction_mode="create_savepoint")
    yield session
    session.close()
    transaction.rollback()
    connection.close()


@pytest.fixture
def client(db: Session) -> Generator[TestClient, None, None]:
    app.dependency_overrides[get_db] = lambda: db
    yield TestClient(app)
    app.dependency_overrides.clear()


def make_article(n: int) -> Article:
    return Article(
        title=f"Article {n}",
        source_name="Test Source",
        source_url="https://example.com",
        canonical_url=f"https://example.com/a/{n}",
    )


def test_list_articles_paginates(client: TestClient, db: Session) -> None:
    db.add_all([make_article(n) for n in range(3)])
    db.flush()
    response = client.get("/api/v1/articles?limit=2&offset=0")
    body = response.json()
    assert response.status_code == 200
    assert len(body["items"]) == 2
    assert body["total"] >= 3
    assert body["limit"] == 2


def test_get_article_returns_article(client: TestClient, db: Session) -> None:
    article = make_article(100)
    db.add(article)
    db.flush()
    response = client.get(f"/api/v1/articles/{article.id}")
    assert response.status_code == 200
    assert response.json()["title"] == "Article 100"


def test_get_article_404(client: TestClient) -> None:
    assert client.get("/api/v1/articles/999999999").status_code == 404


def test_limit_validation(client: TestClient) -> None:
    assert client.get("/api/v1/articles?limit=0").status_code == 422
    assert client.get("/api/v1/articles?limit=101").status_code == 422
