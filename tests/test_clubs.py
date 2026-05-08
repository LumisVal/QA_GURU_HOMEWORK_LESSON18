import pytest
from jsonschema import validate

from schemas.clubs_list_schema import clubs_list_schema


CLUBS_ENDPOINT = "/api/v1/clubs/"


def test_get_clubs_list_status_code(api_session):
    response = api_session.get(
        url=f"https://book-club.qa.guru{CLUBS_ENDPOINT}"
    )

    assert response.status_code == 200
def test_get_clubs_list_schema(api_session):
    response = api_session.get(
        url=f"https://book-club.qa.guru{CLUBS_ENDPOINT}"
    )

    assert response.status_code == 200
    validate(response.json(), clubs_list_schema)
def test_get_clubs_list_has_results_field(api_session):
    response = api_session.get(
        url=f"https://book-club.qa.guru{CLUBS_ENDPOINT}"
    )

    body = response.json()

    assert response.status_code == 200
    assert "results" in body
    assert isinstance(body["results"], list)

@pytest.mark.parametrize("page_size", [1, 2, 5])
def test_clubs_pagination_page_size(api_session, page_size):
    response = api_session.get(
        url=f"https://book-club.qa.guru{CLUBS_ENDPOINT}",
        params={"page_size": page_size}
    )

    body = response.json()

    assert response.status_code == 200
    assert "results" in body
    assert isinstance(body["results"], list)
    assert len(body["results"]) <= page_size

def test_clubs_second_page(api_session):
    response = api_session.get(
        url=f"https://book-club.qa.guru{CLUBS_ENDPOINT}",
        params={"page": 2, "page_size": 2}
    )

    body = response.json()

    assert response.status_code == 200
    assert "results" in body
    assert isinstance(body["results"], list)

@pytest.mark.parametrize("search_value", ["club", "book", "reader"])
def test_clubs_search(api_session, search_value):
    response = api_session.get(
        url=f"https://book-club.qa.guru{CLUBS_ENDPOINT}",
        params={"search": search_value}
    )

    body = response.json()

    assert response.status_code == 200
    assert "results" in body
    assert isinstance(body["results"], list)

def test_clubs_membership_filter(api_session):
    response = api_session.get(
        url=f"https://book-club.qa.guru{CLUBS_ENDPOINT}",
        params={"membership": "open"}
    )

    body = response.json()

    assert response.status_code == 200
    assert "results" in body
    assert isinstance(body["results"], list)