import pytest
from api.courier_api import CourierApi
from data.test_data import generate_courier_data


@pytest.fixture
def courier_api():
    return CourierApi()


@pytest.fixture
def order_api():
    from api.order_api import OrderApi
    return OrderApi()


@pytest.fixture
def registered_courier(courier_api):
    login, password, first_name = generate_courier_data()

    # Регистрируем курьера
    courier_api.create_courier(login, password, first_name)

    yield login, password

    # Удаляем курьера после теста
    login_response = courier_api.login_courier(login, password)
    courier_id = login_response.json()["id"]
    courier_api.delete_courier(courier_id)