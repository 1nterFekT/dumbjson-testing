import pytest
import allure

from schemas.schemas import ProductList


@allure.epic("DummyJSON API")
@allure.feature("Product Listing")
class TestProductListing:

    @allure.story("Сортировка товаров по цене")
    @allure.title("TC-08: Сортировка товаров по цене ({order})")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-08", "REQ-05")
    @pytest.mark.positive
    @pytest.mark.parametrize("order", ["asc", "desc"])
    def test_sort_products_by_price(self, session, base_url, order):
        response = session.get(
            f"{base_url}/products",
            params={"sortBy": "price", "order": order},
            timeout=10,
        )

        assert response.status_code == 200

        data = ProductList.model_validate(response.json())
        prices = [product.price for product in data.products]

        if order == "asc":
            assert prices == sorted(prices)
        else:
            assert prices == sorted(prices, reverse=True)

    @allure.story("Пагинация списка товаров")
    @allure.title("TC-09: Проверка пагинации списка товаров")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-09", "REQ-05")
    @pytest.mark.positive
    @pytest.mark.parametrize("limit", [5, 10, 15])
    def test_products_pagination(self, session, base_url, limit):
        first_response = session.get(
            f"{base_url}/products", params={"limit": limit, "skip": 0}, timeout=10
        )

        second_response = session.get(
            f"{base_url}/products", params={"limit": limit, "skip": limit}, timeout=10
        )

        assert first_response.status_code == 200
        assert second_response.status_code == 200

        first_data = ProductList.model_validate(first_response.json())
        second_data = ProductList.model_validate(second_response.json())

        assert len(first_data.products) == limit
        assert len(second_data.products) == limit

        assert first_data.skip == 0
        assert second_data.skip == limit

        first_ids = {p.id for p in first_data.products}
        second_ids = {p.id for p in second_data.products}

        assert first_ids.isdisjoint(second_ids)
