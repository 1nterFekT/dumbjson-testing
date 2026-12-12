import pytest
import requests

BASE_URL = "https://dummyjson.com"
TIMEOUT = 10


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session")
def session():
    with requests.Session() as s:
        yield s


@pytest.fixture(scope="session")
def product_id():
    return 1


@pytest.fixture(scope="session")
def category():
    return "smartphones"
