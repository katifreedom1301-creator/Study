import json
from collections import defaultdict

def analyze_orders(file_path):
    """
    Анализирует данные о заказах из JSON-файла и возвращает ответы на вопросы.
    """
    # 1. Загружаем данные из файла
    with open(file_path, 'r', encoding='utf-8') as f:
        orders = json.load(f)
    
    max_price = 0
    max_price_order = ""
    
    max_quantity = 0
    max_quantity_order = ""
    
    orders_per_day = defaultdict(int)
    orders_per_user = defaultdict(int)
    total_price_per_user = defaultdict(float)
    
    total_price_all = 0
    total_quantity_all = 0
    count_orders = 0
    
    # 2. Проходим по всем заказам
    for order_num, order_data in orders.items():
        # Извлекаем данные заказа
        price = float(order_data['price'])
        quantity = int(order_data['quantity'])
        date = order_data['date']
        user_id = order_data['user_id']
        
        # ВОПРОС 1: Самый дорогой заказ
        if price > max_price:
            max_price = price
            max_price_order = order_num
        
        # ВОПРОС 2: Заказ с наибольшим количеством товаров
        if quantity > max_quantity:
            max_quantity = quantity
            max_quantity_order = order_num
        
        # ВОПРОС 3: Считаем заказы по дням
        orders_per_day[date] += 1
        
        # ВОПРОС 4: Считаем заказы по пользователям
        orders_per_user[user_id] += 1
        
        # ВОПРОС 5: Суммируем стоимость по пользователям
        total_price_per_user[user_id] += price
        
        # ВОПРОС 6-7: Общие суммы для средних значений
        total_price_all += price
        total_quantity_all += quantity
        count_orders += 1
    
    # 3. Вычисляем ответы на все вопросы
    most_expensive_order = max_price_order

    largest_quantity_order = max_quantity_order

    busiest_day = max(orders_per_day, key=orders_per_day.get)

    most_active_user = max(orders_per_user, key=orders_per_user.get)

    biggest_spender = max(total_price_per_user, key=total_price_per_user.get)

    average_order_price = total_price_all / count_orders if count_orders > 0 else 0

    average_item_price = total_price_all / total_quantity_all if total_quantity_all > 0 else 0
    
    # 4. Формируем и возвращаем результаты
    results = {
        "1. Самый дорогой заказ": {
            "номер": most_expensive_order,
            "стоимость": max_price
        },
        "2. Заказ с наибольшим количеством товаров": {
            "номер": largest_quantity_order,
            "количество товаров": max_quantity
        },
        "3. День с наибольшим количеством заказов": {
            "дата": busiest_day,
            "количество заказов": orders_per_day[busiest_day]
        },
        "4. Самый активный пользователь": {
            "user_id": most_active_user,
            "количество заказов": orders_per_user[most_active_user]
        },
        "5. Пользователь с наибольшей суммарной стоимостью": {
            "user_id": biggest_spender,
            "суммарная стоимость": total_price_per_user[biggest_spender]
        },
        "6. Средняя стоимость заказа": round(average_order_price, 2),
        "7. Средняя стоимость одного товара": round(average_item_price, 2)
    }
    
    return results

# 5. Использование функции
if __name__ == "__main__":
    file_path = "orders_july_2023.json"
    
    try:
        analysis_results = analyze_orders(file_path)
        
        print("=" * 50)
        print("АНАЛИЗ ЗАКАЗОВ ЗА ИЮЛЬ 2023")
        print("=" * 50)
        
        for key, value in analysis_results.items():
            print(f"\n{key}:")
            if isinstance(value, dict):
                for sub_key, sub_value in value.items():
                    print(f"  {sub_key}: {sub_value}")
            else:
                print(f"  {value}")
        
        print("\n" + "=" * 50)
        print("ДОПОЛНИТЕЛЬНАЯ СТАТИСТИКА:")
        print("=" * 50)

        with open(file_path, 'r', encoding='utf-8') as f:
            orders = json.load(f)
        
        print(f"Всего заказов: {len(orders)}")
        
    except FileNotFoundError:
        print(f"Ошибка: Файл '{file_path}' не найден.")
    except json.JSONDecodeError:
        print(f"Ошибка: Файл '{file_path}' содержит некорректный JSON.")
    except KeyError as e:
        print(f"Ошибка в структуре данных: отсутствует ключ {e}")