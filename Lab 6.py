from dataclasses import dataclass
from typing import Callable, Generic, Optional, TypeVar


T = TypeVar("T")
U = TypeVar("U")


# Уровень 1. Извлечение данных из списка заказов

orders = [
    {"id": 1, "total": 1500, "status": "выполнен"},
    {"id": 2, "total": 2300, "status": "в обработке"},
    {"id": 3, "total": 900, "status": "отменён"},
]

totals = list(map(lambda order: order["total"], orders))

print("Уровень 1. Стоимость заказов:")
print(totals)


# Уровень 2. Реализация OptionalBox

@dataclass(frozen=True)
class OptionalBox(Generic[T]):
    value: Optional[T]

    def map(self, func: Callable[[T], U]) -> "OptionalBox[U]":
        if self.value is None:
            return OptionalBox(None)

        return OptionalBox(func(self.value))


# Уровень 3. Безопасный поиск заказа

def find_order(orders: list[dict], order_id: int) -> OptionalBox[dict]:
    order = next(
        (order for order in orders if order["id"] == order_id),
        None
    )
    return OptionalBox(order)


found_order = find_order(orders, 2)
order_total = found_order.map(lambda order: order["total"])

print("\nУровень 3. Поиск заказа:")
print("Найденный заказ:", found_order.value)
print("Стоимость заказа:", order_total.value)

missing_order = find_order(orders, 10)
missing_total = missing_order.map(lambda order: order["total"])

print("Несуществующий заказ:", missing_total.value)


# Уровень 4. Проверка законов функтора

def identity(value):
    return value
def compose(f, g):
    return lambda value: f(g(value))


box = OptionalBox(10)

# Закон идентичности
identity_result = box.map(identity)

print("\nУровень 4. Проверка законов функтора:")
print("Закон идентичности:", identity_result == box)

# Закон композиции
f = lambda x: x + 3
g = lambda x: x * 2

left_side = box.map(compose(f, g))
right_side = box.map(g).map(f)

print("Закон композиции:", left_side == right_side)
print("Результат композиции:", left_side.value)

