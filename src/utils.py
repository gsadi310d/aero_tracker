"""Функции фильтрации, сортировки и вывода самолётов."""


def sort_aeroplanes_ascending(aeroplanes: list) -> list:
    """Сортировка по высоте по возрастанию (ASC) — расширение, не изменение."""
    return sorted(aeroplanes)


def filter_aeroplanes(aeroplanes: list, filter_words: str) -> list:
    """Фильтрует по стране регистрации (регистронезависимо, по подстроке)."""
    if not filter_words or not filter_words.strip():
        return list(aeroplanes)
    words = [word.strip().lower() for word in filter_words.split(",") if word.strip()]
    return [plane for plane in aeroplanes if any(word in plane.country.lower() for word in words)]


def get_aeroplanes_by_altitude(aeroplanes: list, min_altitude: float, max_altitude: float) -> list:
    """Отбирает самолёты в диапазоне высот [min, max]."""
    return [plane for plane in aeroplanes if min_altitude <= plane.altitude <= max_altitude]


def sort_aeroplanes(aeroplanes: list) -> list:
    """Сортировка по высоте по убыванию (DESC)."""
    return sorted(aeroplanes, reverse=True)


def get_top_aeroplanes(aeroplanes: list, top_n: int) -> list:
    """Возвращает топ N самолётов."""
    return aeroplanes[:top_n]


def print_aeroplanes(aeroplanes: list) -> None:
    """Человекочитаемый вывод списка самолётов."""
    if not aeroplanes:
        print("Самолётов по заданным критериям нет")
        return
    for number, plane in enumerate(aeroplanes, start=1):
        print(f"{number}. {plane}")
