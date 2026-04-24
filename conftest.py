import pytest


from utils.helpers import create_user_data, create_listing_data
from utils.api_methods import (
    create_user,
    get_user_token,
    create_listing
)


@pytest.fixture
def created_user():
    user_data = create_user_data()
    response = create_user(user_data)

    if response.status_code != 201:
        pytest.fail(f'Не удалось создать пользователя: {response.text}')

    return user_data


@pytest.fixture
def auth_user(created_user):
    token = get_user_token(
        created_user['email'],
        created_user['password']
    )

    if not token:
        pytest.fail('Не удалось получить access token')

    return {
        'email': created_user['email'],
        'password': created_user['password'],
        'token': token
    }


@pytest.fixture
def created_listing(auth_user):
    payload = create_listing_data()
    response = create_listing(auth_user['token'], payload)

    if response.status_code != 201:
        pytest.fail(f'Не удалось создать объявление: {response.text}')

    listing_id = response.json().get('id')

    if not listing_id:
        pytest.fail('В ответе нет id объявления')

    return {
        'id': listing_id,
        'token': auth_user['token'],
        'data': payload
    }


@pytest.fixture
def second_auth_user():
    second_user = create_user_data()
    create_response = create_user(second_user)

    if create_response.status_code != 201:
        pytest.fail(f'Не удалось создать второго пользователя: {create_response.text}')

    token = get_user_token(
        second_user['email'],
        second_user['password']
    )

    if not token:
        pytest.fail('Не удалось получить токен второго пользователя')

    return {
        'email': second_user['email'],
        'password': second_user['password'],
        'token': token
    }