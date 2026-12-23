from enum import Enum
from dataclasses import dataclass
from typing import TypeVar, Generic, Union


# Уровень 1. Создание перечисления LoadState
class LoadState(Enum):
    LOADING = "loading"
    SUCCESS = "success"
    ERROR = "error"


# Уровень 2. Создание неизменяемого типа User
@dataclass(frozen=True)
class User:
    name: str
    age: int
    email: str


# Уровень 3. Создание типов Success и Failure
T = TypeVar("T")
E = TypeVar("E")


@dataclass(frozen=True)
class Success(Generic[T]):
    value: T


@dataclass(frozen=True)
class Failure(Generic[E]):
    error: E


Result = Union[Success[T], Failure[E]]


# Функция загрузки пользователей
def load_users() -> Result[list[User], str]:
    users = [
        User("Анна", 25, "anna@example.com"),
        User("Борис", 30, "boris@example.com"),
        User("Виктор", 22, "victor@example.com")
    ]

    if not users:
        return Failure("Список пользователей пуст")

    return Success(users)


# Проверка загрузки
result = load_users()

if isinstance(result, Success):
    state = LoadState.SUCCESS
    print("Состояние:", state.value)
    print("Пользователи:")

    for user in result.value:
        print(user)

else:
    state = LoadState.ERROR
    print("Состояние:", state.value)
    print("Ошибка:", result.error)


# Уровень 4. Вычисление мощности типов
print("\nРефлексия:")
print("Количество значений LoadState:", len(LoadState))
print("Количество вариантов Result: 2")
print("Result может содержать Success или Failure.")

print("Мощность Result не ограничена конечным числом,")
print("поскольку он может содержать разные списки пользователей")
print("или разные строки с ошибками.")
