import random


def generate_pnr():
    return f"PNR{random.randint(100000, 999999)}"


def generate_passenger_id():
    return random.randint(
        1000,
        9999
    )