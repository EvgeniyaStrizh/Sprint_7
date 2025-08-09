import requests


class CourierApi:
    def __init__(self):
        self.base_url = "https://qa-scooter.praktikum-services.ru/api/v1/courier"

    def create_courier(self, login = None, password = None, first_name = None):
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name  # Исправлено на camelCase для API
        }
        return requests.post(self.base_url, json=payload)  # Используем json вместо data

    def login_courier(self, login = None, password = None):
        payload = {
            "login": login,
            "password": password
        }
        return requests.post(f"{self.base_url}/login", data=payload)

    def delete_courier(self, courier_id):
        return requests.delete(f"{self.base_url}/{courier_id}")