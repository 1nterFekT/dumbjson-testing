import pytest
import allure


@allure.epic("DummyJSON API")
@allure.feature("Product Search")
class TestProductSearch:
    @allure.story("Поиск товаров")
    @allure.title("TC-05: Поиск товаров по запросу")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-05", "REQ-04")
    @pytest.mark.positive
    def test_search_products(self, session, base_url):
        response = session.get(
            f"{base_url}/products/search", params={"q": "phone"}, timeout=10
        )

        assert response.status_code == 200

        data = response.json()
        assert isinstance(data["products"], list)
        assert len(data["products"]) > 0
        assert data["total"] > 0

    @allure.story("Поиск товаров")
    @allure.title("TC-06: Поиск товаров без совпадений")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-06", "REQ-04")
    @pytest.mark.negative
    def test_search_without_results(self, session, base_url):
        response = session.get(
            f"{base_url}/products/search",
            params={"q": "xyznonexistent123456"},
            timeout=10,
        )

        assert response.status_code == 200

        data = response.json()
        assert data["products"] == []
        assert data["total"] == 0

    @allure.story("Поиск товаров")
    @allure.title("TC-07: Поиск товаров с пустым запросом")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-07", "REQ-04")
    @pytest.mark.negative
    def test_search_empty_query(self, session, base_url):
        response = session.get(
            f"{base_url}/products/search", params={"q": ""}, timeout=10
        )

        assert response.status_code == 200
        # Возможно, сервер может вернуть пустой список при пустом query
        # Ткните, если я забыл пихнуть сюда такую проверку
