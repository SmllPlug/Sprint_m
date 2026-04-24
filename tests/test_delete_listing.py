import allure


from utils import api_methods
from utils.data import SUCCESS_DELETE_MESSAGE


class TestDeleteListing:
    @allure.title('Проверка удаления объявления')
    def test_delete_listing_success(self, created_listing):
        listing_id = created_listing['id']
        token = created_listing['token']

        response = api_methods.delete_listing(token, listing_id)
        response_data = response.json()

        assert response.status_code == 200
        assert response_data['message'] == SUCCESS_DELETE_MESSAGE