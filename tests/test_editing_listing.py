import allure
import pytest

from utils import api_methods
from utils.helpers import create_updated_listing_data
from utils.data import ERROR_EDIT_LISTING


class TestEditListing:
    @allure.title('Проверка редактирования поля объявления: {field_name}')
    @pytest.mark.parametrize(
        'field_name, field_value, expected_value',
        [
            ('category', 'Книги', 'Книги'),
            ('name', 'новое название объявления', 'новое название объявления'),
            ('condition', 'Б/У', 'Б/У'),
            ('city', 'Санкт-Петербург', 'Санкт-Петербург'),
            ('description', 'новое описание объявления', 'новое описание объявления'),
            ('price', '999', 999),
            ('img1', 'null', None)
        ]
    )
    def test_edit_listing_success(self, created_listing, field_name, field_value, expected_value):
        listing_id = created_listing['id']
        token = created_listing['token']
        payload = create_updated_listing_data(**{field_name: field_value})

        response = api_methods.update_listing(token, listing_id, payload)
        response_data = response.json()

        assert response.status_code == 200
        assert response_data[field_name] == expected_value

    @allure.title('Проверка редактирования чужого объявления')
    def test_edit_other_user_listing(self, created_listing, second_auth_user):
        listing_id = created_listing['id']
        payload = create_updated_listing_data()

        response = api_methods.update_listing(
            second_auth_user['token'],
            listing_id,
            payload
        )
        response_data = response.json()

        assert response.status_code == 401
        assert response_data['message'] == ERROR_EDIT_LISTING