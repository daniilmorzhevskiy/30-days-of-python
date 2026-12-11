import importlib.util as _ilu, pathlib
def _load(name):
    here = pathlib.Path(__file__).resolve().parent
    spec = _ilu.spec_from_file_location(f"{here.name}__{name}", here / f"{name}.py")
    mod = _ilu.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

import pytest
pytest.importorskip("fastapi")
pytest.importorskip("httpx")   # FastAPI's TestClient needs httpx
from fastapi.testclient import TestClient


@pytest.fixture
def client():
    mod = _load("app")
    # reset in-memory state between tests
    mod._todos.clear()
    mod._state["next_id"] = 1
    return TestClient(mod.app)


def test_create_returns_201(client):
    resp = client.post("/todos", json={"text": "buy milk"})
    assert resp.status_code == 201
    assert resp.json() == {"id": 1, "text": "buy milk", "done": False}


def test_validation_422_when_text_missing(client):
    # Pydantic rejects a missing required field with 422 automatically.
    assert client.post("/todos", json={}).status_code == 422


def test_list_and_get(client):
    client.post("/todos", json={"text": "a"})
    client.post("/todos", json={"text": "b"})
    assert len(client.get("/todos").json()) == 2
    assert client.get("/todos/2").json()["text"] == "b"


def test_missing_is_404(client):
    assert client.get("/todos/999").status_code == 404


def test_complete_and_delete(client):
    client.post("/todos", json={"text": "a"})
    assert client.patch("/todos/1").json()["done"] is True
    assert client.delete("/todos/1").status_code == 204
    assert client.get("/todos/1").status_code == 404
