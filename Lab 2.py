import re
from collections import Counter
from typing import Optional

# Уровень 1. Разбиение текста на слова
def split_words(text: str) -> list[str]:
    return re.findall(r'\w+', text.lower())


# Уровень 2. Подсчёт частоты слов
def count_word_frequencies(words: list[str]) -> dict[str, int]:
    return dict(Counter(words))


# Уровень 3. Поиск самого частого слова
def top_word(freq: dict[str, int]) -> Optional[str]:
    return max(freq, key=freq.get) if freq else None


# Проверка всех функций
text = "Привет, МИР! Python — отличный язык. Привет, Python!"

words = split_words(text)
frequencies = count_word_frequencies(words)
most_common = top_word(frequencies)

print("Исходный текст:", text)
print("Слова:", words)
print("Частота слов:", frequencies)
print("Самое частое слово:", most_common)

# Проверка пустых данных
print("\nПроверка пустой строки:")
print(split_words(""))

print("\nПроверка пустого списка:")
print(count_word_frequencies([]))

print("\nПроверка пустого словаря:")
print(top_word({}))


# Уровень 4. Рефлексия
print("\nРефлексия:")
print("Побочных эффектов нет.")
print("Исходные данные не изменяются.")
print("Функции детерминированы.")
print("Пустая строка возвращает пустой список.")
