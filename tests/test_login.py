import pytest
from api.courier_api import CourierApi
from data.test_data import generate_courier_data


class TestLogin:
    courier_api = CourierApi()

    @pytest.fixture
    def registered_courier(self):
        login, password, first_name = generate_courier_data()

        # Регистрируем курьера
        self.courier_api.create_courier(login, password, first_name)

        yield login, password

        # Удаляем курьера после теста
        login_response = self.courier_api.login_courier(login, password)
        courier_id = login_response.json()["id"]
        self.courier_api.delete_courier(courier_id)

    def test_login_success(self, registered_courier):
        login, password = registered_courier
        response = self.courier_api.login_courier(login, password)

        assert response.status_code == 200
        assert "id" in response.json()

    def test_login_wrong_password(self, registered_courier):
        login, _ = registered_courier
        response = self.courier_api.login_courier(login, "wrong_password")

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    def test_login_wrong_login(self, registered_courier):
        _, password = registered_courier
        response = self.courier_api.login_courier("wrong_login", password)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_missing_field(self, registered_courier, missing_field):
        login, password = registered_courier
        payload = {
            "login": login,
            "password": password
        }
        payload.pop(missing_field)

        response = self.courier_api.login_courier(**payload)
        # если поле password отсутствует то апи возвращает 504 ошибку
        if missing_field == "password":
            assert response.status_code == 504
        else:
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для входа"

    def test_login_non_existent_user(self):
        response = self.courier_api.login_courier("nonexistent", "password")
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"