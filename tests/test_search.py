import pytest
import allure

from schemas.schemas import ProductList


@allure.epic("DummyJSON API")
@allure.feature("Product Search")
class TestProductSearch:

    @allure.story("Поиск товаров")
    @allure.title("TC-05: Поиск товаров по запросу {query}")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-05", "REQ-04")
    @pytest.mark.positive
    @pytest.mark.parametrize("query", ["phone", "laptop", "watch"])
    def test_search_products(self, session, base_url, query):
        response = session.get(
            f"{base_url}/products/search", params={"q": query}, timeout=10
        )

        assert response.status_code == 200

        data = ProductList.model_validate(response.json())

        assert len(data.products) > 0
        assert data.total > 0

    @allure.story("Поиск товаров")
    @allure.title("TC-06: Поиск товаров без совпадений")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-06", "REQ-04")
    @pytest.mark.negative
    @pytest.mark.parametrize(
        "query", ["xyznonexistent123456", "unknownproduct999", "nothingfound"]
    )
    def test_search_without_results(self, session, base_url, query):
        response = session.get(
            f"{base_url}/products/search", params={"q": query}, timeout=10
        )

        assert response.status_code == 200

        data = ProductList.model_validate(response.json())

        assert data.products == []
        assert data.total == 0

    @allure.story("Поиск товаров")
    @allure.title("TC-07: Поиск с пустым запросом")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-07", "REQ-04")
    @pytest.mark.negative
    @pytest.mark.parametrize(
        "query, expected_status",
        [
            ("", 200),
            (" ", 400),
        ],
    )
    def test_search_empty_query(self, session, base_url, query, expected_status):
        response = session.get(
            f"{base_url}/products/search", params={"q": query}, timeout=10
        )

        assert response.status_code == expected_status

        if expected_status == 200:
            data = ProductList.model_validate(response.json())
            assert isinstance(data.products, list)
