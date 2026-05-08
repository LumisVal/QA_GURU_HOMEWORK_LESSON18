import pytest
import requests


BASE_URL = "https://book-club.qa.guru"


@pytest.fixture(scope="session")
def api_session():
    session = requests.Session()
    session.headers.update({
        "Accept": "application/json"
    })
    return session