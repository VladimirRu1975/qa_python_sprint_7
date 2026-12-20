import pytest
from helpers.api_helpers import register_courier, login_courier, delete_courier, generate_random_string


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
    assert response.status_code == 201, f"Не удалось создать курьера: {response.text}"
    
    login_response = login_courier({"login": login, "password": password})
    courier_id = login_response.json().get("id")
    
    yield {
        "login": login,
        "password": password,
        "firstName": first_name,
        "id": courier_id
    }
    
    if courier_id:
        delete_courier(courier_id)