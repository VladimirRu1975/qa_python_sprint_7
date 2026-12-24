import allure
from helpers.api_helpers import register_courier, generate_random_string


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

        # Подготовка к teardown: передаём данные для удаления в фикстуру
        cleanup_courier(login, password)

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_courier_duplicate_login_returns_error(self, courier):
        # courier уже создан фикстурой — это предусловие
        payload = {
            "login": courier["login"],
            "password": courier["password"],
            "firstName": courier["firstName"]
        }

        # Пытаемся создать второго курьера с теми же данными
        response = register_courier(payload)

        assert response.status_code in [400, 409]
        assert "message" in response.json()
        