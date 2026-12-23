"""Точка входа: взаимодействие с пользователем."""

from src.aeroplane import Aeroplane
from src.api import AeroplanesAPI
from src.saver import JSONSaver
from src.utils import (
    filter_aeroplanes,
    get_aeroplanes_by_altitude,
    get_top_aeroplanes,
    print_aeroplanes,
    sort_aeroplanes,
)


def user_interaction() -> None:
    """Консольный сценарий работы с трекером самолётов."""
    country = input("Введите название страны: ").strip()
    if not country:
        print("Название страны не может быть пустым")
        return

    print("Получаем данные о самолётах...")
    api = AeroplanesAPI()
    states = api.get_aeroplanes(country)
    if not states:
        print("Не удалось получить данные (ошибка сети или нет данных по стране)")
        return

    aeroplanes = Aeroplane.cast_to_object_list(states)
    if not aeroplanes:
        print("В воздушном пространстве страны сейчас нет самолётов")
        return

    saver = JSONSaver()
    for plane in aeroplanes:
        saver.add_aeroplane(plane)
    print(f"Сохранено в файл: {len(aeroplanes)} самолётов")

    try:
        top_n = int(input("Введите количество самолетов для топа по высоте: "))
    except ValueError:
        print("Топ не показан: введено не число")
    else:
        if top_n > 0:
            sorted_desc = sort_aeroplanes(aeroplanes)
            print(f"\nТоп {top_n} самолётов по высоте:")
            print_aeroplanes(get_top_aeroplanes(sorted_desc, top_n))
        else:
            print("Топ не показан: число должно быть положительным")

    filter_words = input("Введите названия стран для фильтрации (через запятую): ")
    print("\nСамолёты по стране регистрации:")
    print_aeroplanes(filter_aeroplanes(aeroplanes, filter_words))

    altitude_range = input("Введите диапазон высот (мин, макс) в метрах: ")
    try:
        min_altitude, max_altitude = [float(part) for part in altitude_range.split(",")]
    except ValueError:
        print("Диапазон высот не показан: нужен формат «мин, макс»")
    else:
        ranged = get_aeroplanes_by_altitude(aeroplanes, min_altitude, max_altitude)
        print("\nСамолёты в диапазоне высот:")
        print_aeroplanes(sort_aeroplanes(ranged))


if __name__ == "__main__":
    user_interaction()
