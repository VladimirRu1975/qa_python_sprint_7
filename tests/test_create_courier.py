import allure
from helpers.api_helpers import register_courier, login_courier, generate_random_string


@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_all_fields_created(self, cleanup_courier):
        login = generate_random_string(10)
        password = generate_random_string(10)
        payload = {"login": login, "password": password, "firstName": "Test"}

        response = register_courier(payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

        # Получаем id курьера и передаём в фикстуру для удаления
        login_response = login_courier({"login": login, "password": password})
        courier_id = login_response.json().get("id")
        assert courier_id is not None, "Не удалось получить id курьера"
        cleanup_courier(courier_id)

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_courier_duplicate_login_returns_error(self, cleanup_courier):
        login = generate_random_string(10)
        password = generate_random_string(10)
        payload = {"login": login, "password": password, "firstName": "Test"}

        response1 = register_courier(payload)
        assert response1.status_code == 201

        response2 = register_courier(payload)
        assert response2.status_code in [400, 409]
        assert "message" in response2.json()

        login_response = login_courier({"login": login, "password": password})
        courier_id = login_response.json().get("id")
        assert courier_id is not None, "Не удалось получить id курьера"
        cleanup_courier(courier_id)