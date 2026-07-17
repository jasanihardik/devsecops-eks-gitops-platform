from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_list_items_returns_items() -> None:
    response = client.get("/api/v1/items")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_and_get_item() -> None:
    create_response = client.post(
        "/api/v1/items",
        json={"name": "pipeline-artifact", "description": "Release metadata"},
    )

    assert create_response.status_code == 201
    item_id = create_response.json()["id"]

    get_response = client.get(f"/api/v1/items/{item_id}")
    assert get_response.status_code == 200
    assert get_response.json()["name"] == "pipeline-artifact"


def test_get_missing_item_returns_404() -> None:
    response = client.get("/api/v1/items/999999")

    assert response.status_code == 404
