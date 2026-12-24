import allure
from helpers.api_helpers import accept_order


@allure.feature("Принятие заказа")
class TestAcceptOrder:

    @allure.title("Успешное принятие заказа")
    def test_accept_order_success(self, courier, order):
        response = accept_order(order["id"], courier["id"])
        
        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.title("Ошибка при принятии без id курьера")
    def test_accept_order_no_courier_id_returns_error(self, order):
        response = accept_order(order["id"], None)
        
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для поиска"

    @allure.title("Ошибка при принятии с неверным id курьера")
    def test_accept_order_wrong_courier_id_returns_error(self, order):
        response = accept_order(order["id"], 99999999)
        
        assert response.status_code == 404
        assert "message" in response.json()

    @allure.title("Ошибка при принятии без id заказа")
    def test_accept_order_no_order_id_returns_error(self, courier):
        response = accept_order(0, courier["id"])
        
        assert response.status_code == 404
        assert "message" in response.json()

    @allure.title("Ошибка при принятии с неверным id заказа")
    def test_accept_order_wrong_order_id_returns_error(self, courier):
        response = accept_order(99999999, courier["id"])
        
        assert response.status_code == 404
        assert "message" in response.json()
        
        