from functools import partial


# Уровень 1. Каррированная функция filter_by
filter_by = lambda key: lambda value: lambda items: [
    item for item in items if item.get(key) == value
]


# Исходные данные
items = [
    {"name": "apple", "category": "fruit"},
    {"name": "carrot", "category": "vegetable"},
    {"name": "banana", "category": "fruit"},
    {"name": "potato", "category": "vegetable"}
]


# Проверка каррированной функции
filter_by_category = filter_by("category")
filter_fruits = filter_by_category("fruit")

result = filter_fruits(items)

print("Уровень 1. Фрукты:", result)


# Уровень 2. Использование functools.partial
def filter_by_func(key, value, items):
    return [
        item for item in items
        if item.get(key) == value
    ]


filter_by_category_partial = partial(
    filter_by_func, "category"
)

filter_fruits_partial = partial(
    filter_by_category_partial, "fruit"
)

result_partial = filter_fruits_partial(items)

print("\nУровень 2. Фрукты через partial:", result_partial)


# Уровень 3. Каррированная функция greater_than
greater_than = lambda threshold: lambda x: x > threshold

numbers = [1, 6, 8, 2, 9, 3, 12]

over_five = greater_than(5)

filtered_numbers = list(filter(over_five, numbers))

print("\nУровень 3. Исходные числа:", numbers)
print("Числа больше 5:", filtered_numbers)


# Уровень 4. Рефлексия
print("\nУровень 4. Рефлексия:")
print("Каррирование позволяет фиксировать аргументы.")
print("partial создаёт специализированные функции.")
print("Код становится удобнее для повторного использования.")
print("Обойтись можно обычными функциями, но код будет менее гибким.")
