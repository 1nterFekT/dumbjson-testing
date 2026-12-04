import pytest
import allure


@allure.epic("DummyJSON API")
@allure.feature("Product Categories")
class TestProductCategories:
    @allure.story("Получение списка категорий")
    @allure.title("TC-16: Получение списка категорий")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-16", "REQ-08")
    @pytest.mark.positive
    def test_get_categories(self, session, base_url):
        response = session.get(f"{base_url}/products/category-list", timeout=10)
        assert response.status_code == 200

        categories = response.json()
        assert isinstance(categories, list)
        assert len(categories) > 0
        assert all(isinstance(item, str) for item in categories)

    @allure.story("Фильтрация товаров по категории")
    @allure.title("TC-17: Фильтрация товаров по существующей категории")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-17", "REQ-08")
    @pytest.mark.positive
    def test_filter_products_by_category(self, session, base_url, category):
        response = session.get(f"{base_url}/products/category/{category}", timeout=10)
        assert response.status_code == 200

        data = response.json()
        assert len(data["products"]) > 0

        for product in data["products"]:
            assert product["category"] == category

    @allure.story("Фильтрация товаров по категории")
    @allure.title("TC-18: Фильтрация по несуществующей категории")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("TC-18", "REQ-08")
    @pytest.mark.negative
    def test_filter_by_nonexistent_category(self, session, base_url):
        response = session.get(
            f"{base_url}/products/category/nonexistent-category", timeout=10
        )

        assert response.status_code == 200
        assert response.json()["products"] == []
