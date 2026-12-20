import allure
import pytest
from helpers.api_helpers import create_order


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с цветом: {colors}")
    @pytest.mark.parametrize("colors", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_colors(self, colors):
        payload = {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 142 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2025-06-06",
            "comment": "Saske, come back to Konoha",
        }
        if colors:
            payload["color"] = colors

        response = create_order(payload)
        
        assert response.status_code == 201
        assert "track" in response.json()
        
        