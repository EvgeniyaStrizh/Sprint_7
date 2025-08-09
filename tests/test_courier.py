import pytest
from api.courier_api import CourierApi
from data.test_data import generate_courier_data


class TestCourier:
    courier_api = CourierApi()

    @pytest.fixture
    def courier_data(self):
        return generate_courier_data()

    def test_create_courier_success(self, courier_data):
        login, password, first_name = courier_data
        response = self.courier_api.create_courier(login, password, first_name)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

        # Удаляем курьера после теста
        login_response = self.courier_api.login_courier(login, password)
        courier_id = login_response.json()["id"]
        delete_response = self.courier_api.delete_courier(courier_id)
        assert delete_response.status_code == 200

    def test_create_duplicate_courier(self, courier_data):
        login, password, first_name = courier_data

        # Создаем первого курьера
        response1 = self.courier_api.create_courier(login, password, first_name)
        assert response1.status_code == 201

        # Пытаемся создать такого же курьера
        response2 = self.courier_api.create_courier(login, password, first_name)
        assert response2.status_code == 409
        assert response2.json()["message"] == "Этот логин уже используется. Попробуйте другой."

        # Удаляем курьера после теста
        login_response = self.courier_api.login_courier(login, password)
        courier_id = login_response.json()["id"]
        delete_response = self.courier_api.delete_courier(courier_id)
        assert delete_response.status_code == 200

    @pytest.mark.parametrize("missing_field", ["login", "password", "firstName"])
    def test_create_courier_missing_field(self, courier_data, missing_field):
        login, password, first_name = courier_data
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        payload.pop(missing_field)

        # Передаем параметры как словарь, а не kwargs
        response = self.courier_api.create_courier(
            login=payload.get("login"),
            password=payload.get("password"),
            first_name=payload.get("firstName")
        )
        # если поле firstName отсутствует то апи возвращает 201 ok
        if missing_field == "firstName":
            assert response.status_code == 201
            assert response.json()["ok"] == True
        else:
            assert response.status_code == 400
            assert response.json()["message"] == f"Недостаточно данных для создания учетной записи"

