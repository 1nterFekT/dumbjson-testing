import pytest
import requests

BASE_URL = "https://dummyjson.com"

# Ограничение времени ожидания ответа
TIMEOUT = 10


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


# Общая сессия на весь запуск тестов
@pytest.fixture(scope="session")
def session():
    with requests.Session() as s:
        yield s


# ID существующего товара
@pytest.fixture(scope="session")
def product_id():
    return 1


# Категория для проверок фильтрации
@pytest.fixture(scope="session")
def category():
    return "smartphones"
