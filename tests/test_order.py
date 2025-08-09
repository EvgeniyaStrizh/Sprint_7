import pytest
from api.order_api import OrderApi
from data.test_data import generate_order_data


class TestOrder:
    order_api = OrderApi()

    @pytest.fixture
    def order_data(self):
        return generate_order_data()

    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        None
    ])
    def test_create_order_with_different_colors(self, order_data, color):
        response = self.order_api.create_order(color=color, **order_data)

        assert response.status_code == 201
        assert "track" in response.json()

    def test_get_orders_list(self):
        response = self.order_api.get_orders_list()

        assert response.status_code == 200
        assert isinstance(response.json()["orders"], list)
        assert len(response.json()["orders"]) > 0

    def test_get_order_by_track(self, order_data):
        # Создаем заказ
        create_response = self.order_api.create_order(**order_data)
        track = create_response.json()["track"]

        # Получаем заказ по треку
        get_response = self.order_api.get_order_by_track(track)

        assert get_response.status_code == 200
        assert "order" in get_response.json()