"""
Authentication Test Cases
"""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_login():
    """
    Test user login.
    """

    response = client.post(
        "/auth/login",
        data={
            "username": "prachi@yopmail.com",
            "password": "admin123",
        },
    )

    # Helpful while debugging (optional)
    print(response.status_code)
    print(response.json())

    assert response.status_code == 200

    body = response.json()

    assert "access_token" in body
    assert body["token_type"] == "bearer"