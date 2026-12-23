import csv
from io import StringIO
from typing import Optional


# Уровень 1. Разбор CSV-файла
def parse_csv(data: str) -> list[dict]:
    reader = csv.DictReader(StringIO(data))
    return [dict(row) for row in reader]


# Уровень 2. Вычисление общей выручки
def compute_revenue(rows: list[dict]) -> float:
    return sum(
        float(row["quantity"]) * float(row["price"])
        for row in rows
    )


# Уровень 3. Поиск товара с максимальной выручкой
def top_item(rows: list[dict]) -> Optional[dict]:
    if not rows:
        return None

    return max(
        rows,
        key=lambda row: float(row["quantity"]) * float(row["price"])
    )


# Исходные данные в формате CSV
data = """date,item,quantity,price
2026-01-10,Ноутбук,2,50000
2026-01-11,Телефон,5,30000
2026-01-12,Планшет,3,20000
2026-01-13,Наушники,10,3000
2026-01-14,Монитор,4,15000
"""


# Проверка уровня 1
rows = parse_csv(data)

print("Уровень 1. Разбор CSV:")
for row in rows:
    print(row)


# Проверка уровня 2
revenue = compute_revenue(rows)

print("\nУровень 2. Общая выручка:")
print(revenue)


# Проверка уровня 3
best_item = top_item(rows)

print("\nУровень 3. Товар с максимальной выручкой:")
print(best_item)


# Проверка пустых данных
empty_data = ""

empty_rows = parse_csv(empty_data)

print("\nПроверка пустых данных:")
print("Результат parse_csv:", empty_rows)
print("Общая выручка:", compute_revenue(empty_rows))
print("Самый прибыльный товар:", top_item(empty_rows))


# Уровень 4. Рефлексия
print("\nУровень 4. Рефлексия:")

print("1. Побочные эффекты отсутствуют.")
print("2. Исходные данные не изменяются.")
print("3. Функции детерминированы.")
print("4. Пустой CSV возвращает пустой список.")
print("5. Выручка для пустого списка равна 0.")
print("6. Для пустого списка top_item возвращает None.")
