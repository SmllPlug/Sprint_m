import allure


from utils import api_methods


class TestLoginUser:
    @allure.title('Проверка авторизации пользователя')
    def test_login_user_success(self, created_user):
        payload  = created_user
        response = api_methods.login_user(payload['email'], payload['password'])
        response_data = response.json()
        assert response.status_code == 201
        assert response_data["user"]["email"] == created_user['email']
        assert "token" in response_data
        assert "access_token" in response_data["token"]