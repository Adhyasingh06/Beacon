from collections.abc import Callable, Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

from app.database.session import get_db
from app.main import app


class FakeSession:
    def __init__(self, fail: bool) -> None:
        self.fail = fail

    def execute(self, *args: object, **kwargs: object) -> None:
        if self.fail:
            raise OperationalError("SELECT 1", {}, Exception("database down"))


def make_override(fail: bool) -> Callable[[], Generator[FakeSession, None, None]]:
    def override_get_db() -> Generator[FakeSession, None, None]:
        yield FakeSession(fail)

    return override_get_db


@pytest.fixture
def client() -> Generator[TestClient, None, None]:
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_health_ok_when_database_reachable(client: TestClient) -> None:
    app.dependency_overrides[get_db] = make_override(fail=False)
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


def test_health_503_when_database_down(client: TestClient) -> None:
    app.dependency_overrides[get_db] = make_override(fail=True)
    response = client.get("/api/v1/health")
    assert response.status_code == 503
    assert response.json() == {"detail": "Database unavailable"}
