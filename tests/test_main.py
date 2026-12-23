from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_buy_success():
    response = client.post("/buy?product_id=1&quantity=2")
    assert response.status_code == 200
    assert response.json()["remaining"] == 8


def test_not_enough_stock():
    response = client.post("/buy?product_id=1&quantity=500")
    assert response.status_code == 409


def test_product_not_found():
    response = client.post("/buy?product_id=99&quantity=1")
    assert response.status_code == 404