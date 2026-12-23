import pytest
import requests
from helpers.api_helpers import (
    register_courier,
    login_courier,
    delete_courier,
    create_order,
    get_order_by_track,
    generate_random_string
)
from helpers.constants import BASE_URL


@pytest.fixture
def courier():
    """Создает нового курьера и удаляет его после теста."""
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    response = register_courier(payload)
    if response.status_code != 201:
        pytest.fail(f"Не удалось создать курьера: {response.text}")

    login_response = login_courier({"login": login, "password": password})
    courier_id = login_response.json().get("id")

    yield {
        "login": login,
        "password": password,
        "firstName": first_name,
        "id": courier_id
    }

    if courier_id:
        try:
            delete_courier(courier_id)
        except Exception:
            pass


@pytest.fixture
def order():
    """Создает заказ, получает его id через track и отменяет после теста."""
    payload = {
        "firstName": "Test",
        "lastName": "User",
        "address": "Test address",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2025-06-06",
        "comment": "Test comment",
    }

    response = create_order(payload)
    if response.status_code != 201:
        pytest.fail(f"Не удалось создать заказ: {response.text}")

    track = response.json().get("track")
    if track is None:
        pytest.fail("В ответе нет track")

    track_response = get_order_by_track(track)
    if track_response.status_code != 200:
        pytest.fail(f"Не удалось получить заказ по track: {track_response.text}")

    order_id = track_response.json().get("order", {}).get("id")

    yield {"track": track, "id": order_id}

    if track:
        try:
            requests.put(f"{BASE_URL}/orders/cancel", params={"track": track})
        except Exception:
            pass


@pytest.fixture
def cleanup_courier():
    """Фикстура для удаления курьера по логину и паролю."""
    couriers = []

    def add(login, password):
        couriers.append((login, password))

    yield add

    for login, password in couriers:
        try:
            login_response = login_courier({"login": login, "password": password})
            courier_id = login_response.json().get("id")
            if courier_id:
                delete_courier(courier_id)
        except Exception:
            pass
        
        