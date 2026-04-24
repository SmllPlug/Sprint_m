import allure


from utils import helpers
from utils import api_methods
from utils.data import ERROR_REGISTER


class TestCreateUser:
    @allure.title('Проверка создания пользователя')
    def test_create_user_success(self):
        user_data = helpers.create_user_data()
        response = api_methods.create_user(user_data)
        response_data = response.json()
        assert response.status_code == 201
        assert response_data["user"]["email"] == user_data['email']
        assert "access_token" in response_data

    @allure.title('Проверка создания пользователя с существующим email')
    def test_create_user_with_existing_email(self, created_user):
        payload = created_user
        response = api_methods.create_user(payload)
        response_data = response.json()
        assert response.status_code == 400
        assert response_data["message"] == ERROR_REGISTER