import random


def generate_event() -> dict:
    events = [
        {
            "name": "Праздник",
            "demand_factor": 1.3,
            "purchase_factor": 1.0
        },
        {
            "name": "Дождь",
            "demand_factor": 0.8,
            "purchase_factor": 1.0
        },
        {
            "name": "Подорожание поставок",
            "demand_factor": 1.0,
            "purchase_factor": 1.15
        },
        {
            "name": "Обычный день",
            "demand_factor": 1.0,
            "purchase_factor": 1.0
        }
    ]

    return random.choice(events)

def calculate_purchase_prices(products: dict, event: dict) -> dict:
    new_prices = {}

    for name, info in products.items():
        old_price = info["purchase_price"]
        factor = event["purchase_factor"]

        new_price = round(old_price * factor)
        new_prices[name] = max(1, new_price)

    return new_prices
