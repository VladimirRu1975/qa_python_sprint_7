import requests
import random
import string
from helpers.constants import BASE_URL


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


def accept_order(order_id, courier_id):
    """Отправляет PUT-запрос на принятие заказа."""
    params = {"courierId": courier_id} if courier_id is not None else {}
    return requests.put(f"{BASE_URL}/orders/accept/{order_id}", params=params)


def get_order_by_track(track):
    """Отправляет GET-запрос на получение заказа по треку."""
    return requests.get(f"{BASE_URL}/orders/track", params={"t": track})

