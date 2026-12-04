import pytest
import allure


@allure.epic("DummyJSON API")
@allure.feature("Products")
class TestProducts:
    @allure.story("Получение списка товаров")
    @allure.title("TC-01: Получение списка товаров")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.tag("TC-01", "REQ-01")
    @pytest.mark.smoke
    @pytest.mark.positive
    def test_get_products(self, session, base_url):
        response = session.get(f"{base_url}/products", timeout=10)
        assert response.status_code == 200

        data = response.json()
        assert isinstance(data["products"], list)
        assert len(data["products"]) > 0
        assert data["total"] > 0
        assert data["limit"] > 0
        assert data["skip"] == 0

    @allure.story("Получение товара")
    @allure.title("TC-02: Проверка структуры товара")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-02", "REQ-02")
    @pytest.mark.positive
    def test_product_structure(self, session, base_url):
        response = session.get(f"{base_url}/products/1", timeout=10)
        assert response.status_code == 200

        product = response.json()

        required_fields = [
            "id",
            "title",
            "description",
            "category",
            "price",
            "rating",
            "stock",
        ]

        for field in required_fields:
            assert field in product

        assert isinstance(product["id"], int)
        assert isinstance(product["title"], str)
        assert isinstance(product["price"], (int, float))

    @allure.story("Получение товара")
    @allure.title("TC-03: Получение товара по ID")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.tag("TC-03", "REQ-02")
    @pytest.mark.positive
    def test_get_product_by_id(self, session, base_url, product_id):
        response = session.get(f"{base_url}/products/{product_id}", timeout=10)
        assert response.status_code == 200
        assert response.json()["id"] == product_id

    @allure.story("Получение товара")
    @allure.title("TC-04: Получение несуществующего товара")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-04", "REQ-03")
    @pytest.mark.negative
    def test_get_nonexistent_product(self, session, base_url):
        response = session.get(f"{base_url}/products/999999", timeout=10)
        assert response.status_code == 404
