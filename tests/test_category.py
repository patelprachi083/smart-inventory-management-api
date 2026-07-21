from tests.conftest import client


def test_get_categories():

    response = client.get(

        "/categories"
    )

    assert response.status_code == 200