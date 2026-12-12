import pytest
import allure

from schemas.schemas import ProductMutation, DeletedProduct


@allure.epic("DummyJSON API")
@allure.feature("Product CRUD")
class TestProductCRUD:

    @allure.story("Создание товара")
    @allure.title("TC-10: Создание товара")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.tag("TC-10", "REQ-06")
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.parametrize(
        "title, price, category",
        [
            ("Test Product", 99.99, "smartphones"),
            ("Gaming Laptop", 1499.99, "laptops"),
            ("Smart Watch", 199.50, "mens-watches"),
        ],
    )
    def test_create_product(self, session, base_url, title, price, category):
        payload = {"title": title, "price": price, "category": category}

        response = session.post(f"{base_url}/products/add", json=payload, timeout=10)

        assert response.status_code == 201

        product = ProductMutation.model_validate(response.json())

        assert product.id > 0
        assert product.title == title
        assert product.price == price
        assert product.category == category

    @allure.story("Обновление товара")
    @allure.title("TC-11: Полное обновление товара")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-11", "REQ-06")
    @pytest.mark.positive
    @pytest.mark.parametrize(
        "product_id, title",
        [
            (1, "Updated Product One"),
            (2, "Updated Product Two"),
            (3, "Updated Product Three"),
        ],
    )
    def test_update_product(self, session, base_url, product_id, title):
        payload = {"title": title}

        response = session.put(
            f"{base_url}/products/{product_id}", json=payload, timeout=10
        )

        assert response.status_code == 200

        product = ProductMutation.model_validate(response.json())

        assert product.id == product_id
        assert product.title == title

    @allure.story("Обновление товара")
    @allure.title("TC-12: Частичное обновление товара")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-12", "REQ-06")
    @pytest.mark.positive
    @pytest.mark.parametrize(
        "product_id, price", [(1, 199.99), (2, 299.99), (3, 399.99)]
    )
    def test_patch_product(self, session, base_url, product_id, price):
        payload = {"price": price}

        response = session.patch(
            f"{base_url}/products/{product_id}", json=payload, timeout=10
        )

        assert response.status_code == 200

        product = ProductMutation.model_validate(response.json())

        assert product.id == product_id
        assert product.price == price

    @allure.story("Удаление товара")
    @allure.title("TC-13: Удаление товара")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-13", "REQ-06")
    @pytest.mark.positive
    @pytest.mark.parametrize("product_id", [1, 2, 3])
    def test_delete_product(self, session, base_url, product_id):
        response = session.delete(f"{base_url}/products/{product_id}", timeout=10)

        assert response.status_code == 200

        product = DeletedProduct.model_validate(response.json())

        assert product.id == product_id
        assert product.isDeleted is True
        assert isinstance(product.deletedOn, str)

    @allure.story("Обновление товара")
    @allure.title("TC-14: Обновление несуществующего товара")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-14", "REQ-07")
    @pytest.mark.negative
    @pytest.mark.parametrize("product_id", [999999, 999998, 999997])
    def test_update_nonexistent_product(self, session, base_url, product_id):
        response = session.put(
            f"{base_url}/products/{product_id}",
            json={"title": "Unknown Product"},
            timeout=10,
        )

        assert response.status_code == 404

    @allure.story("Удаление товара")
    @allure.title("TC-15: Удаление несуществующего товара")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-15", "REQ-07")
    @pytest.mark.negative
    @pytest.mark.parametrize("product_id", [999999, 999998, 999997])
    def test_delete_nonexistent_product(self, session, base_url, product_id):
        response = session.delete(f"{base_url}/products/{product_id}", timeout=10)

        assert response.status_code == 404
