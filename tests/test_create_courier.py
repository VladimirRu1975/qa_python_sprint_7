import allure
from helpers.api_helpers import register_courier, generate_random_string


@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_all_fields_created(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        payload = {"login": login, "password": password, "firstName": "Test"}
        
        response = register_courier(payload)
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_courier_duplicate_login_returns_error(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        payload = {"login": login, "password": password, "firstName": "Test"}
        
        response1 = register_courier(payload)
        assert response1.status_code == 201
        
        response2 = register_courier(payload)
        assert response2.status_code in [400, 409]
        assert "message" in response2.json()