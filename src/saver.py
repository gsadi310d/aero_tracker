"""Классы хранилища: абстрактный Saver и JSONSaver."""
from abc import ABC, abstractmethod

import json


class Saver(ABC):
    """Абстрактный класс хранилища самолётов."""

    @abstractmethod
    def add_aeroplane(self, aeroplane) -> None:
        """Добавляет самолёт в хранилище."""

    @abstractmethod
    def get_aeroplanes_by_criteria(self, **criteria) -> list:
        """Возвращает данные из хранилища по критериям."""

    @abstractmethod
    def delete_aeroplane(self, aeroplane) -> None:
        """Удаляет самолёт из хранилища."""


class JSONSaver(Saver):
    """Хранит самолёты в JSON-файле."""

    def __init__(self, filename: str = "data/aeroplanes.json") -> None:
        self.__filename = filename
        self.__aeroplanes: list[dict] = []
        self.__read_file()

    def __read_file(self) -> None:
        try:
            with open(self.__filename, encoding="utf-8") as file:
                data = json.load(file)
            self.__aeroplanes = data if isinstance(data, list) else []
        except (FileNotFoundError, json.JSONDecodeError):
            self.__aeroplanes = []

    def __save_to_file(self) -> None:
        try:
            with open(self.__filename, "w", encoding="utf-8") as file:
                json.dump(self.__aeroplanes, file, ensure_ascii=False, indent=2)
        except OSError as error:
            print(f"Не удалось сохранить файл: {error}")

    def add_aeroplane(self, aeroplane) -> None:
        """Добавляет самолёт, избегая дубликатов по-позывному."""
        entry = aeroplane.to_dict() if hasattr(aeroplane, "to_dict") else aeroplane
        callsign = entry.get("callsign")
        if any(item.get("callsign") == callsign for item in self.__aeroplanes):
            return
        self.__aeroplanes.append(entry)
        self.__save_to_file()

    def get_aeroplanes_by_criteria(self, **criteria) -> list:
        """Фильтрует по стране регистрации и диапазону высот."""
        country = criteria.get("country")
        min_altitude = criteria.get("min_altitude")
        max_altitude = criteria.get("max_altitude")
        result = list(self.__aeroplanes)
        if country:
            result = [item for item in result if item.get("country") == country]
        if min_altitude is not None:
            result = [item for item in result if (item.get("altitude") or 0) >= min_altitude]
        if max_altitude is not None:
            result = [item for item in result if (item.get("altitude") or 0) <= max_altitude]
        return result

    def delete_aeroplane(self, aeroplane) -> None:
        """Удаляет самолёт по-позывному."""
        callsign = (
            aeroplane.callsign if hasattr(aeroplane, "callsign") else aeroplane.get("callsign")
        )
        before = len(self.__aeroplanes)
        self.__aeroplanes = [item for item in self.__aeroplanes if item.get("callsign") != callsign]
        if len(self.__aeroplanes) != before:
            self.__save_to_file()

    # Заглушки под будущую интеграцию с БД — не удалять
    def connect(self) -> None:
        """Заглушка: подключение к базе данных."""

    def create_table(self) -> None:
        """Заглушка: создание таблицы в базе данных."""
