from tests.conftest import client


def test_inventory():

    response = client.get(

        "/inventory"
    )

    assert response.status_code == 200