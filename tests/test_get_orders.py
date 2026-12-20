import allure
from helpers.api_helpers import get_orders_list


@allure.feature("Список заказов")
class TestGetOrders:

    @allure.title("Получение списка заказов")
    def test_get_orders_list_returns_orders(self):
        response = get_orders_list()
        
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)
        
        