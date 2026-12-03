import random

def generate_event() -> dict:
    events = [
        {"name": "Праздник", "demand_factor": 1.3, "purchase_factor": 1.0},
        {"name": "Дождь", "demand_factor": 0.8, "purchase_factor": 1.0},
        {"name": "Подорожание поставок", "demand_factor": 1.0, "purchase_factor": 1.15},
        {"name": "Обычный день", "demand_factor": 1.0, "purchase_factor": 1.0},
        {"name": "Успешная реклама магазина", "demand_factor": 1.25, "purchase_factor": 1.0},
        {"name": "Негативные отзывы покупателей", "demand_factor": 0.75, "purchase_factor": 1.0},
        {"name": "Начало учебного года", "demand_factor": 1.15, "purchase_factor": 1.0},
        {"name": "Экономический кризис", "demand_factor": 0.8, "purchase_factor": 1.1},
        {"name": "Дефицит товаров у поставщиков", "demand_factor": 1.0, "purchase_factor": 1.2},
        {"name": "Снижение цен поставщиками", "demand_factor": 1.0, "purchase_factor": 0.85},
        {"name": "Открытие магазина-конкурента", "demand_factor": 0.7, "purchase_factor": 1.0},
        {"name": "Закрытие магазина-конкурента", "demand_factor": 1.2, "purchase_factor": 1.0},
        {"name": "Городской фестиваль", "demand_factor": 1.35, "purchase_factor": 1.0},
        {"name": "Проблемы с доставкой", "demand_factor": 1.0, "purchase_factor": 1.1},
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
