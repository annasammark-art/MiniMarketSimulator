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