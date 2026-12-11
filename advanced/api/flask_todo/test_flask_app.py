import importlib.util as _ilu, pathlib
def _load(name):
    here = pathlib.Path(__file__).resolve().parent
    spec = _ilu.spec_from_file_location(f"{here.name}__{name}", here / f"{name}.py")
    mod = _ilu.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

import pytest
pytest.importorskip("flask")


@pytest.fixture
def client():
    mod = _load("app")
    application = mod.create_app()
    application.testing = True
    return application.test_client()


def test_create_returns_201(client):
    resp = client.post("/todos", json={"text": "buy milk"})
    assert resp.status_code == 201
    body = resp.get_json()
    assert body["text"] == "buy milk"
    assert body["done"] is False
    assert body["id"] == 1


def test_create_requires_text(client):
    resp = client.post("/todos", json={})
    assert resp.status_code == 400


def test_list_and_get(client):
    client.post("/todos", json={"text": "a"})
    client.post("/todos", json={"text": "b"})
    assert len(client.get("/todos").get_json()) == 2
    assert client.get("/todos/2").get_json()["text"] == "b"


def test_get_missing_is_404(client):
    assert client.get("/todos/999").status_code == 404


def test_complete_and_delete(client):
    client.post("/todos", json={"text": "a"})
    assert client.patch("/todos/1").get_json()["done"] is True
    assert client.delete("/todos/1").status_code == 204
    assert client.get("/todos/1").status_code == 404
