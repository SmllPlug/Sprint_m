import random
import string

from allure import step

from utils.data import (
    REGISTER_PASSWORD,
    LISTING_NAME,
    DEFAULT_CATEGORY,
    UPDATED_LISTING_NAME,
    UPDATED_CATEGORY,
    CONDITION_NEW,
    CITY_MOSCOW,
    UPDATED_CITY,
    DESCRIPTION,
    UPDATED_DESCRIPTION,
    PRICE,
    UPDATED_PRICE,
    EMPTY_IMAGE_VALUE
)


@step('Генерация email длиной {length}')
def email_generator(length=10):
    letters = string.ascii_lowercase
    local_part = ''.join(random.choice(letters) for _ in range(length))
    return f'{local_part}@mail.ru'


@step('Создание данных пользователя')
def create_user_data():
    email = email_generator()
    return {
        'email': email,
        'password': REGISTER_PASSWORD,
        'submitPassword': REGISTER_PASSWORD
    }


@step('Создание данных объявления')
def create_listing_data(category=DEFAULT_CATEGORY):
    return {
        'name': LISTING_NAME,
        'category': category,
        'condition': CONDITION_NEW,
        'city': CITY_MOSCOW,
        'description': DESCRIPTION,
        'price': PRICE
    }


@step('Создание обновленных данных объявления')
def create_updated_listing_data(**kwargs):
    payload = {
        'name': UPDATED_LISTING_NAME,
        'category': UPDATED_CATEGORY,
        'condition': CONDITION_NEW,
        'city': UPDATED_CITY,
        'description': UPDATED_DESCRIPTION,
        'price': UPDATED_PRICE,
        'img1': EMPTY_IMAGE_VALUE,
        'img2': EMPTY_IMAGE_VALUE,
        'img3': EMPTY_IMAGE_VALUE
    }
    payload.update(kwargs)
    return payload