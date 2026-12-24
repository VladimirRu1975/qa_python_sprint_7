import allure
from helpers.api_helpers import login_courier, register_courier, generate_random_string


@allure.feature("Логин курьера")
class TestLoginCourier:

    @allure.title("Успешная авторизация курьера")
    def test_login_courier_success(self, courier):
        response = login_courier({
            "login": courier["login"],
            "password": courier["password"]
        })
        
        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Ошибка при неверном логине или пароле")
    def test_login_courier_wrong_credentials_returns_error(self, courier):
        response = login_courier({
            "login": courier["login"],
            "password": "wrong_password"
        })
        
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Ошибка при отсутствии логина")
    def test_login_courier_no_login_returns_error(self, courier):
        response = login_courier({
            "password": courier["password"]
        })
        
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"

    @allure.title("Ошибка при отсутствии пароля")
    def test_login_courier_no_password_returns_error(self, courier):
        response = login_courier({
            "login": courier["login"]
        })
        
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"

    @allure.title("Ошибка при авторизации под несуществующим пользователем")
    def test_login_courier_nonexistent_user_returns_error(self):
        response = login_courier({
            "login": generate_random_string(10),
            "password": generate_random_string(10)
        })
        
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"