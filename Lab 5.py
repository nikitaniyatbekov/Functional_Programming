from functools import reduce


# Исходные данные
students = [
    {"name": "Анна", "age": 20, "grade": 4.5},
    {"name": "Борис", "age": 22, "grade": 3.8},
    {"name": "Виктор", "age": 19, "grade": 4.2},
    {"name": "Галина", "age": 21, "grade": 4.9},
    {"name": "Дмитрий", "age": 23, "grade": 3.5},
]


# Уровень 1. Использование map
student_info = list(map(
    lambda student: (
        f"Имя: {student['name']}, "
        f"Оценка: {student['grade']}"
    ),
    students
))

print("Уровень 1. Информация о студентах:")
for info in student_info:
    print(info)


# Уровень 2. Использование filter
selected_students = list(filter(
    lambda student: student["grade"] > 4.0,
    students
))

print("\nУровень 2. Студенты с оценкой выше 4.0:")
for student in selected_students:
    print(student)


# Уровень 3. Использование reduce
total_age = reduce(
    lambda total, student: total + student["age"],
    selected_students,
    0
)

average_age = (
    total_age / len(selected_students)
    if selected_students
    else None
)

print("\nУровень 3. Вычисление среднего возраста:")
print("Суммарный возраст:", total_age)
print("Средний возраст:", average_age)


# Уровень 4. Рефлексия
print("\nУровень 4. Рефлексия:")
print("map преобразует каждый элемент.")
print("filter отбирает элементы по условию.")
print("reduce объединяет элементы в один результат.")
print("Исходный список студентов не изменяется.")
print("Функциональный подход делает обработку данных более компактной.")
