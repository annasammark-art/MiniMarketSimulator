print("Добро пожаловать в MiniMarketSimulator!")
import tkinter as tk
from tkinter import simpledialog, messagebox
import msvcrt
def wait_for_space() -> None:
    while True:
        key = msvcrt.getwch()
        if key == " ":
            break
while True:
    try:
        money = int(input("Введите стартовый капитал:  "))
        if 1000 <= money <= 10000:
            print("Замечательная сумма!")
            break
        elif 0 < money < 1000:
            print("Боюсь, этого количества не хватит. Минимальная сумма - 1.000 руб.)")
        elif money > 10000:
            print("Столько средств иметь нечестно, выберите сумму до 10.000 руб.")
        else:
            print("Капитал должен быть больше нуля.")
    except ValueError:
        print("Пожалуйста, введите целое число.")
while True:
    try:
        max_days = int(input("Введите количество игровых дней:  "))
        if 1 <= max_days <= 7:
            break
        else:
            print("Можно выбрать от 1 до 7 дней")
    except ValueError:
        print("Пожалуйста, введите целое число.")
day = 1
current_event = {
    "name": "Обычный день",
    "demand_factor": 1.0,
    "purchase_factor": 1.0
}
day_history = []
print("Игра начинается!")
print("Нажмите пробел, чтобы продолжить!")
wait_for_space()
print("День", day, "из", max_days)
wait_for_space()
print("Деньги магазина:", money, "рублей")
print("Нажмите пробел, чтобы посмотреть список товаров!")
wait_for_space()
products = {
    "Бананы (500 г)": {
        "purchase_price": 55,
        "sell_price": 80,
        "competitor_price": 80,
        "stock": 0
    },
    "Апельсины (500 г)": {
        "purchase_price": 75,
        "sell_price": 110,
        "competitor_price": 110,
        "stock": 0
    },
    "Яблоки (500 г)": {
        "purchase_price": 50,
        "sell_price": 75,
        "competitor_price": 75,
        "stock": 0
    },
    "Мука (1 кг)": {
        "purchase_price": 60,
        "sell_price": 85,
        "competitor_price": 85,
        "stock": 0
    },
    "Яйца (10 шт.)": {
        "purchase_price": 85,
        "sell_price": 120,
        "competitor_price": 120,
        "stock": 0
    },
    "Творог (180 г)": {
        "purchase_price": 90,
        "sell_price": 125,
        "competitor_price": 125,
        "stock": 0
    },
    "Сыр (200 г)": {
        "purchase_price": 135,
        "sell_price": 195,
        "competitor_price": 195,
        "stock": 0
    },
    "Свинина (500 г)": {
        "purchase_price": 170,
        "sell_price": 235,
        "competitor_price": 235,
        "stock": 0
    },
    "Курица (500 г)": {
        "purchase_price": 105,
        "sell_price": 145,
        "competitor_price": 145,
        "stock": 0
    },
    "Говядина (300 г)": {
        "purchase_price": 190,
        "sell_price": 255,
        "competitor_price": 255,
        "stock": 0
    },
    "Огурцы (500 г)": {
        "purchase_price": 55,
        "sell_price": 80,
        "competitor_price": 80,
        "stock": 0
    },
    "Помидоры (500 г)": {
        "purchase_price": 80,
        "sell_price": 110,
        "competitor_price": 110,
        "stock": 0
    },
    "Картофель (1 кг)": {
        "purchase_price": 40,
        "sell_price": 60,
        "competitor_price": 60,
        "stock": 0
    },
    "Гречка (800 г)": {
        "purchase_price": 65,
        "sell_price": 95,
        "competitor_price": 95,
        "stock": 0
    },
    "Рис (800 г)": {
        "purchase_price": 80,
        "sell_price": 110,
        "competitor_price": 110,
        "stock": 0
    },
    "Пшено (800 г)": {
        "purchase_price": 45,
        "sell_price": 70,
        "competitor_price": 70,
        "stock": 0
    },
    "Вода (1,5 л)": {
        "purchase_price": 30,
        "sell_price": 50,
        "competitor_price": 50,
        "stock": 0
    },
    "Сок (1 л)": {
        "purchase_price": 80,
        "sell_price": 115,
        "competitor_price": 115,
        "stock": 0
    },
    "Печенье (200 г)": {
        "purchase_price": 60,
        "sell_price": 85,
        "competitor_price": 85,
        "stock": 0
    },
    "Шоколад (90 г)": {
        "purchase_price": 75,
        "sell_price": 105,
        "competitor_price": 105,
        "stock": 0
    }
}
purchase_costs = {}
for name in products:
    purchase_costs[name] = []

print("\nТовары нашего магазина:")
for name, info in products.items():
    print(
        name,
        "- Цена закупки:", info["purchase_price"],
        "руб. | Остаток:", info["stock"]
    )
def buy_product(product_name: str, quantity: int) -> tuple[bool, str]:
    global money
    if product_name not in products:
        return False, "Такого товара нет."
    elif quantity <= 0:
        return False, "Пожалуйста, введите число больше нуля."
    else:
        product = products[product_name]
        total_cost = product["purchase_price"] * quantity
        if total_cost <= money:
            money = money - total_cost
            product["stock"] = product["stock"] + quantity
            purchase_costs[product_name].extend(
                [products[product_name]["purchase_price"]] * quantity
            )

            print("Покупка успешна!")
            print("Потрачено:", total_cost, "рублей")
            print("Осталось денег:", money, "рублей")
            print("Количество товара на складе:", product["stock"])

            return True, "Покупка успешна!"
        else:
            return False, "Недостаточно денег для покупки!"
def calculate_demand(product_name: str) -> int:
    product = products[product_name]
    sell_price = product["sell_price"]
    competitor_price = product["competitor_price"]
    base_demand = 5
    price_ratio = sell_price / competitor_price
    demand = round(base_demand * (2 - price_ratio))
    demand = round(demand*current_event["demand_factor"])
    return max(0, demand)
def sell_products():
    global money
    total_sold = 0
    total_revenue = 0
    total_cost = 0
    for product_name, product in products.items():
        demand = calculate_demand(product_name)
        sold = min(demand, product["stock"])
        product["stock"] = product["stock"] - sold
        revenue = product["sell_price"]*sold
        money = money + revenue
        total_sold += sold
        total_revenue += revenue
        cost = sum(purchase_costs[product_name][:sold])
        del purchase_costs[product_name][:sold]
        total_cost += cost
        buttons[product_name].config(
            text = product_button_text(product_name)
        )
    money_label.config(
    text = f"Капитал магазина: {money} руб."
        )
    return total_sold, total_revenue, total_cost
window = tk.Tk()
window.title("MiniMarketSimulator")
window.geometry("1200x850")
money_label = tk.Label(
        window, 
        text = f"Капитал магазина: {money} рублей",
        font = ("Arial", 18),
        fg = "green"
    )
money_label.pack(pady = 10)
day_label = tk.Label(
    window,
    text = f"День {day} из {max_days}",
    font = ("Arial", 14)
)
day_label.pack(pady = 2)
def next_day() -> None:
    global day, current_event
    total_sold, total_revenue, total_cost = sell_products()
    total_profit = total_revenue - total_cost
    day_result = {
        "day": day,
        "sold": total_sold,
        "revenue": total_revenue,
        "cost": total_cost,
        "profit": total_profit,
        "money": money
    }
    day_history.append(day_result)
    overall_profit = sum(result["profit"] for result in day_history)
    if day >= max_days:
        messagebox.showinfo(
            "Игра окончена",
            f"Последний игровой день завершен!\n"
            f"Продано упаковок: {total_sold}\n"
            f"Выручка: {total_revenue}\n"
            f"Себестоимость продаж: {total_cost}\n"
            f"Прибыль: {overall_profit}\n"
            f"Итоговый капитал: {money}"
        )
        next_day_button.config(state = "disabled")
        return
    day = day + 1
    current_event = generate_event()
    demand_change = round(
        (current_event["demand_factor"] - 1) * 100
    )
    if demand_change > 0:
        event_message = f"Спрос увеличится на {demand_change}%."
    elif demand_change < 0:
        event_message = f"Спрос уменьшится на {abs(demand_change)}%."
    else:
        event_message = "Спрос не изменится."
    purchase_change = round(
        (current_event["purchase_factor"] - 1) * 100
    )
    if purchase_change > 0:
        event_message += (
            f"\nЗакупочные цены увеличатся на {purchase_change}%."
        )
    elif purchase_change < 0:
        event_message += (
            f"\nЗакупочные цены уменьшатся на {abs(purchase_change)}%."
        )

    day_label.config(
        text = f"День {day} из {max_days}")
    new_competitor_prices = change_competitor_prices(products)
    for name, new_price in new_competitor_prices.items():
        products[name]["competitor_price"] = new_price
    new_purchase_prices = calculate_purchase_prices(products, current_event)
    for name, new_price in new_purchase_prices.items():
        products[name]["purchase_price"] = new_price
    for name in products:
        buttons[name].config(text = product_button_text(name))

    messagebox.showinfo(
        "Итоги дня:",
        f"Продано упаковок: {total_sold}\n"
        f"Выручка: {total_revenue}\n"
        f"Себестоимость продаж: {total_cost}\n"
        f"Прибыль: {total_profit}\n"
        f"Начинается день {day} из {max_days}!\n"
        f"Событие нового дня: {current_event['name']}\n"
        f"{event_message}"

    )
next_day_button = tk.Button(window, text = "Следующий день", command = next_day)
next_day_button.pack(pady = 2)
def show_history() -> None:
    if len(day_history) ==0:
        messagebox.showinfo(
            "История игры",
            "Пока нет завершенных дней"
        )
        return
    history_text = ""
    for result in day_history:
        history_text = history_text + (
            f"День {result['day']}\n"
            f"Продано: {result['sold']}\n"
            f"Выручка: {result['revenue']}\n"
            f"Прибыль: {result['profit']}\n"
            f"Капитал: {result['money']}\n"
        )
    messagebox.showinfo(
        "История игры",
        history_text
    )
history_text_button = tk.Button(
        window,
        text = "История игры",
        command = show_history
    )
history_text_button.pack(pady = 2)
def selected_product(product_name: str) -> None:
    selected_label.config(text = "Вы выбрали: "+ product_name)
    quantity = simpledialog.askinteger("Закупка товара", "Сколько упаковок хотите закупить?", minvalue = 1 )
    if quantity is None:
        return
    success, message = buy_product(product_name, quantity)
    if success:
        money_label.config(text = f"Капитал магазина: {money} рублей")
        product = products[product_name]
        buttons[product_name].config(
            text=product_button_text(product_name)
        )

        messagebox.showinfo( "Результат", f"Покупка успешна!\n"
                            f"Товар: {product_name}\n"
                            f"Куплено упаковок: {quantity}\n"
                            f"Осталось денег: {money}\n"
                            f"Всего упаковок на складе: {products[product_name]['stock']}"
                            )
    else:
        messagebox.showerror("Ошибка", message)
selected_label = tk.Label(window, text = "Выберите товар для закупки", font = ("Arial", 16) )
selected_label.pack(pady = 10)
buttons_frame = tk.Frame(window)
buttons_frame.pack()
buttons = {}
def product_button_text(product_name: str) -> str:
    product = products[product_name]
    difference = product["sell_price"] - product["competitor_price"]
    if difference > 0:
        comparison = f"Дороже на {difference} руб."
    elif difference < 0:
        comparison = f"Дешевле на {-difference} руб."
    else:
        comparison = "Цены равны"
    return (
        f"{product_name}\n"
        f"Закупка: {product['purchase_price']} | Продажа: {product['sell_price']}\n"
        f"Конкурент: {product['competitor_price']} | {comparison}\n"
        f"На складе: {product['stock']} уп."
    )
for number, product_name in enumerate(products):
    price = products[product_name]["purchase_price"]
    stock = products[product_name]["stock"]
    sell_price = products[product_name]["sell_price"]
    button = tk.Button(buttons_frame, 
                        text = product_button_text(product_name),
                        width = 38, height = 4,
                    command = lambda name = product_name: selected_product(name)
    )
                
    #Каждая кнопка запоминает своё название товара и передаёт его в функцию select_product()
    button.grid(row = number // 4, column = number % 4, padx = 5, pady = 2)
    buttons[product_name] = button
product_price = tk.StringVar(value = list(products.keys())[0])
def change_sell_price () -> None:
    product_name = product_price.get()
    product = products[product_name]
    new_price = simpledialog.askinteger(
        f"Изменение цены: \n",
        f"Введите цену продажи для {product_name}: \n"
        f"Текущая цена: {product['sell_price']} \n",
        minvalue = product['purchase_price'] + 1,
        parent = window 
    )
    if new_price is None:
        return
    product["sell_price"] = new_price
    competitor_price = product["competitor_price"]
    if new_price > competitor_price:
        difference = new_price - competitor_price
        comparison = f"Наша цена выше на {difference} руб."
    elif new_price < competitor_price:
        difference = competitor_price - new_price
        comparison = f"Наша цена ниже на {difference} руб."
    else:
        comparison = f"Наши цены одинаковые."
    buttons[product_name].config(
        text=product_button_text(product_name)
    )
    messagebox.showinfo("Цена изменена",
                        f"Наша цена продажи: {new_price}\n"
                        f"Цена конкурента: {competitor_price}\n"
                        f"{comparison}")
tk.OptionMenu(window, product_price, *products.keys()).pack(pady = 5)
tk.Button(window, text = "Изменить цену продажи", command = change_sell_price).pack(pady = 5)
#команда Tkinter, которая запускает работу графического окна
#и позволяет программе реагировать на действия пользователя.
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
import random
def change_competitor_prices(products: dict) -> dict:
    new_prices = {}
    for name, info in products.items():
        old_price = info["competitor_price"]
        change = random.randint(-10, 10)
        new_price = round(old_price * (1 + change / 100))
        new_price = max(1, new_price)
        new_prices[name] = new_price
    return new_prices
window.mainloop()

    
