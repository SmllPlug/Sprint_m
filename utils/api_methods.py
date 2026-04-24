import requests


from allure import step
from requests_toolbelt import MultipartEncoder


from utils.urls import Urls


@step('Создание пользователя')
def create_user(payload):
    return requests.post(Urls.SIGN_UP_URL, json=payload)

@step('Авторизация пользователя')
def login_user(email, password):
    payload = {
        'email': email,
        'password': password
    }
    return requests.post(Urls.SIGN_IN_URL, json=payload)

@step('Получение токена пользователя')
def get_user_token(email, password):
    response = login_user(email, password)
    return response.json()['token']['access_token']

@step('Создание объявления')
def create_listing(token, payload):
    multipart_data = MultipartEncoder(
        fields={key: str(value) for key, value in payload.items()}
    )
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': multipart_data.content_type
    }
    return requests.post(Urls.CREATE_LISTING_URL, data=multipart_data, headers=headers)

@step('Редактирование объявления с id {listing_id}')
def update_listing(token, listing_id, payload):
    multipart_data = MultipartEncoder(
        fields={key: str(value) for key, value in payload.items()}
    )
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': multipart_data.content_type
    }
    return requests.patch(
        f'{Urls.UPDATE_OFFER_URL}{listing_id}',
        headers=headers,
        data=multipart_data
    )


@step('Удаление объявления с id {listing_id}')
def delete_listing(token, listing_id):
    headers = {
        'Authorization': f'Bearer {token}'
    }
    return requests.delete(
        f'{Urls.DELETE_LISTING_URL}{listing_id}',
        headers=headers
    )