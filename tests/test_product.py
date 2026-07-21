from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_products():

    # Login
    login_response = client.post(
        "/auth/login",
        data={
            "username": "prachi1@yopmail.com",
            "password": "admin123"
        },
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    # Get Products
    response = client.get(
        "/products/",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 200

    data = response.json()

    # Pagination checks
    assert isinstance(data, dict)

    assert "page" in data
    assert "limit" in data
    assert "total_records" in data
    assert "total_pages" in data
    assert "items" in data

    assert isinstance(data["items"], list)