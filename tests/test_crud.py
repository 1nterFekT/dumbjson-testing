import pytest
import allure


@allure.epic("DummyJSON API")
@allure.feature("Product CRUD")
class TestProductCRUD:
    @allure.story("Создание товара")
    @allure.title("TC-10: Создание товара")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.tag("TC-10", "REQ-06")
    @pytest.mark.smoke
    @pytest.mark.positive
    def test_create_product(self, session, base_url):
        payload = {"title": "Test Product", "price": 99.99, "category": "smartphones"}
        response = session.post(f"{base_url}/products/add", json=payload, timeout=10)
        assert response.status_code == 201

        product = response.json()
        assert "id" in product
        assert product["id"] > 0
        assert product["title"] == payload["title"]
        assert product["price"] == payload["price"]
        assert product["category"] == payload["category"]

    @allure.story("Обновление товара")
    @allure.title("TC-11: Полное обновление товара")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-11", "REQ-06")
    @pytest.mark.positive
    def test_update_product(self, session, base_url, product_id):
        payload = {"title": "Updated Test Product"}

        response = session.put(
            f"{base_url}/products/{product_id}", json=payload, timeout=10
        )

        assert response.status_code == 200

        product = response.json()
        assert product["id"] == product_id
        assert product["title"] == payload["title"]

    @allure.story("Обновление товара")
    @allure.title("TC-12: Частичное обновление товара")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-12", "REQ-06")
    @pytest.mark.positive
    def test_patch_product(self, session, base_url, product_id):
        payload = {"price": 199.99}

        response = session.patch(
            f"{base_url}/products/{product_id}", json=payload, timeout=10
        )

        assert response.status_code == 200

        product = response.json()
        assert product["id"] == product_id
        assert product["price"] == payload["price"]

    @allure.story("Удаление товара")
    @allure.title("TC-13: Удаление товара")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-13", "REQ-06")
    @pytest.mark.positive
    def test_delete_product(self, session, base_url, product_id):
        response = session.delete(f"{base_url}/products/{product_id}", timeout=10)

        assert response.status_code == 200

        product = response.json()
        assert product["id"] == product_id
        assert product["isDeleted"] is True
        assert isinstance(product["deletedOn"], str)

    @allure.story("Обновление товара")
    @allure.title("TC-14: Обновление несуществующего товара")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-14", "REQ-07")
    @pytest.mark.negative
    def test_update_nonexistent_product(self, session, base_url):
        response = session.put(
            f"{base_url}/products/999999", json={"title": "Unknown Product"}, timeout=10
        )

        assert response.status_code == 404

    @allure.story("Удаление товара")
    @allure.title("TC-15: Удаление несуществующего товара")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-15", "REQ-07")
    @pytest.mark.negative
    def test_delete_nonexistent_product(self, session, base_url):
        response = session.delete(f"{base_url}/products/999999", timeout=10)
        assert response.status_code == 404
