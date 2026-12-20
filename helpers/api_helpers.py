import requests
import random
import string

BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"


def generate_random_string(length):
    """Генерирует случайную строку из букв нижнего регистра."""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def register_courier(payload):
    """Отправляет POST-запрос на создание курьера."""
    return requests.post(f"{BASE_URL}/courier", data=payload)


def login_courier(payload):
    """Отправляет POST-запрос на авторизацию курьера."""
    return requests.post(f"{BASE_URL}/courier/login", data=payload)


def delete_courier(courier_id):
    """Отправляет DELETE-запрос на удаление курьера."""
    return requests.delete(f"{BASE_URL}/courier/{courier_id}")


def create_order(payload):
    """Отправляет POST-запрос на создание заказа."""
    return requests.post(f"{BASE_URL}/orders", json=payload)


def get_orders_list(params=None):
    """Отправляет GET-запрос на получение списка заказов."""
    return requests.get(f"{BASE_URL}/orders", params=params)