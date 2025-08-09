import random
import string

def generate_random_string(length):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def generate_courier_data():
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    return login, password, first_name

def generate_order_data():
    return {
        "first_name": generate_random_string(5),
        "last_name": generate_random_string(8),
        "address": generate_random_string(15),
        "metro_station": random.randint(1, 10),
        "phone": "+7" + ''.join([str(random.randint(0, 9)) for _ in range(10)]),
        "rent_time": random.randint(1, 7),
        "delivery_date": "2023-06-06",
        "comment": generate_random_string(20)
    }