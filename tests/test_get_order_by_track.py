import allure
from helpers.api_helpers import get_order_by_track


@allure.feature("Получение заказа по номеру")
class TestGetOrderByTrack:

    @allure.title("Успешное получение заказа по треку")
    def test_get_order_by_track_success(self, order):
        response = get_order_by_track(order["track"])
        
        assert response.status_code == 200
        assert "order" in response.json()
        assert response.json()["order"]["track"] == order["track"]

    @allure.title("Ошибка при получении заказа без номера")
    def test_get_order_by_track_no_track_returns_error(self):
        response = get_order_by_track("")
        
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для поиска"

    @allure.title("Ошибка при получении заказа с несуществующим номером")
    def test_get_order_by_track_nonexistent_track_returns_error(self):
        response = get_order_by_track(99999999)
        
        assert response.status_code == 404
        assert "message" in response.json()
        
        