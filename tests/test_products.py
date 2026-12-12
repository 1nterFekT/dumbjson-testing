import pytest
import allure

from schemas.schemas import Product, ProductList


@allure.epic("DummyJSON API")
@allure.feature("Products")
class TestProducts:

    @allure.story("Получение списка товаров")
    @allure.title("TC-01: Получение списка товаров")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.tag("TC-01", "REQ-01")
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.parametrize("limit", [10, 20])
    def test_get_products(self, session, base_url, limit):
        response = session.get(
            f"{base_url}/products", params={"limit": limit}, timeout=10
        )

        assert response.status_code == 200

        data = ProductList.model_validate(response.json())

        assert len(data.products) == limit
        assert data.total > 0
        assert data.limit == limit
        assert data.skip == 0

    @allure.story("Получение товара")
    @allure.title("TC-02: Проверка структуры товара")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-02", "REQ-02")
    @pytest.mark.positive
    @pytest.mark.parametrize("product_id", [1, 2, 3])
    def test_product_structure(self, session, base_url, product_id):
        response = session.get(f"{base_url}/products/{product_id}", timeout=10)

        assert response.status_code == 200

        product = Product.model_validate(response.json())

        assert product.id == product_id
        assert isinstance(product.title, str)
        assert isinstance(product.price, float)

    @allure.story("Получение товара")
    @allure.title("TC-03: Получение товара по ID")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.tag("TC-03", "REQ-02")
    @pytest.mark.positive
    @pytest.mark.parametrize("product_id", [1, 2, 5])
    def test_get_product_by_id(self, session, base_url, product_id):
        response = session.get(f"{base_url}/products/{product_id}", timeout=10)

        assert response.status_code == 200

        product = Product.model_validate(response.json())

        assert product.id == product_id

    @allure.story("Получение товара")
    @allure.title("TC-04: Получение несуществующего товара")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-04", "REQ-03")
    @pytest.mark.negative
    @pytest.mark.parametrize("product_id", [999999, 999998, 999997])
    def test_get_nonexistent_product(self, session, base_url, product_id):
        response = session.get(f"{base_url}/products/{product_id}", timeout=10)

        assert response.status_code == 404
