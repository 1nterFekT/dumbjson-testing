import pytest
import allure

from schemas.schemas import ProductList, categories_adapter


@allure.epic("DummyJSON API")
@allure.feature("Product Categories")
class TestProductCategories:

    @allure.story("Получение списка категорий")
    @allure.title("TC-16: Получение списка категорий")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-16", "REQ-08")
    @pytest.mark.positive
    @pytest.mark.parametrize("check_nonempty", [True, True])
    def test_get_categories(self, session, base_url, check_nonempty):
        response = session.get(f"{base_url}/products/category-list", timeout=10)

        assert response.status_code == 200

        categories = categories_adapter.validate_python(response.json())

        if check_nonempty:
            assert len(categories) > 0

    @allure.story("Фильтрация товаров по категории")
    @allure.title("TC-17: Фильтрация товаров по категории {category}")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-17", "REQ-08")
    @pytest.mark.positive
    @pytest.mark.parametrize("category", ["smartphones", "laptops", "mens-watches"])
    def test_filter_products_by_category(self, session, base_url, category):
        response = session.get(f"{base_url}/products/category/{category}", timeout=10)

        assert response.status_code == 200

        data = ProductList.model_validate(response.json())

        assert len(data.products) > 0

        for product in data.products:
            assert product.category == category

    @allure.story("Фильтрация товаров по категории")
    @allure.title("TC-18: Фильтрация по несуществующей категории")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-18", "REQ-08")
    @pytest.mark.negative
    @pytest.mark.parametrize(
        "category", ["nonexistent-category", "unknown-category", "invalid-category"]
    )
    def test_filter_by_nonexistent_category(self, session, base_url, category):
        response = session.get(f"{base_url}/products/category/{category}", timeout=10)

        assert response.status_code == 200

        data = ProductList.model_validate(response.json())

        assert data.products == []
