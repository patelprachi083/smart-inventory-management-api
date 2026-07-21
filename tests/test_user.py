from tests.conftest import client
import uuid

def test_create_user():

    email = f"{uuid.uuid4()}@yopmail.com"

    response = client.post(

        "/users/",

        json={

            "name": "Prachi",

            "email": email,

            "password": "Password@123",

            "role": "admin"

        }

    )

    assert response.status_code == 201