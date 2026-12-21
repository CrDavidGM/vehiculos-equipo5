import pytest
from fastapi.testclient import TestClient


@pytest.fixture(scope="module")
def client(tmp_path_factory):
    mp = pytest.MonkeyPatch()
    db_path = tmp_path_factory.mktemp("db") / "test.db"
    mp.setenv("DATABASE_URL", f"sqlite:///{db_path}")

    from app.main import app, engine

    with TestClient(app) as test_client:
        yield test_client

    engine.dispose()
    mp.undo()


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_crud(client):
    r = client.post("/vehiculos", json={
        "placa": "ABC-123",
        "peso": 12500
    })
    assert r.status_code == 201
    id = r.json()["id"]

    r = client.get(f"/vehiculos/{id}")
    assert r.status_code == 200
    assert r.json()["placa"] == "ABC-123"

    r = client.put(f"/vehiculos/{id}", json={
        "placa": "ABC-123",
        "peso": 13000
    })
    assert r.status_code == 200
    assert float(r.json()["peso"]) == 13000

    r = client.delete(f"/vehiculos/{id}")
    assert r.status_code == 200

    r = client.get(f"/vehiculos/{id}")
    assert r.status_code == 404


def test_peso_invalido(client):
    r = client.post("/vehiculos", json={
        "placa": "ABC-123",
        "peso": -100
    })
    assert r.status_code == 422


def test_url_legacy(client):
    from app.main import normalizar_database_url

    anterior = "postgresql://usuario:clave@localhost/incubadora"
    esperado = "postgresql+psycopg://usuario:clave@localhost/incubadora"

    assert normalizar_database_url(anterior) == esperado
