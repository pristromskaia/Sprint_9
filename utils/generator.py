from faker import Faker

fake = Faker()


def generate_registration_data():
    return {
        "name": fake.first_name(),
        "last_name": fake.last_name(),
        "username": f"user_{fake.unique.random_number(8)}",
        "email": fake.unique.email(),
        "password": f"Qa{fake.random_number(6)}Zx",
    }
