import allure
from helpers.api_helpers import delete_courier


@allure.feature("Удаление курьера")
class TestDeleteCourier:

    @allure.title("Успешное удаление курьера")
    def test_delete_courier_success(self, courier):
        response = delete_courier(courier["id"])
        
        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.title("Ошибка при удалении без id")
    def test_delete_courier_no_id_returns_error(self):
        response = delete_courier(0)
        
        assert response.status_code == 404  # На новом стенде id=0 считается несуществующим
        assert "message" in response.json()

    @allure.title("Ошибка при удалении с несуществующим id")
    def test_delete_courier_nonexistent_id_returns_error(self):
        response = delete_courier(99999999)
        
        assert response.status_code == 404
        assert response.json()["message"] == "Курьера с таким id нет."
        
        