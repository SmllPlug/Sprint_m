import allure
import pytest


from utils import api_methods
from utils.helpers import create_listing_data
from utils.data import CATEGORIES


class TestCreateListing:
    @allure.title('Проверка создания объявления с категорией {category}')
    @pytest.mark.parametrize('category', CATEGORIES)
    def test_create_listing_success(self, auth_user, category):
        payload = create_listing_data(category)
        response = api_methods.create_listing(auth_user['token'], payload)
        response_data = response.json()
        assert response.status_code == 201
        assert response_data['category'] == category
        assert response_data['name'] == payload['name']