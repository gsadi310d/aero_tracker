"""Класс самолёта с валидацией и сравнением."""

from __future__ import annotations

from abc import ABC, abstractmethod


class BaseAeroplane(ABC):
    """Абстрактный интерфейс летательного аппарата."""

    @abstractmethod
    def to_dict(self) -> dict:
        """Словарь объекта для хранилища."""

    @abstractmethod
    def __str__(self) -> str:
        """Человекочитаемое описание."""


class Aeroplane(BaseAeroplane):
    """Самолёт: позывной, страна регистрации, скорость, высота, вертикальная скорость, на земле."""

    def __init__(
        self,
        callsign: str,
        country: str,
        velocity: float,
        altitude: float,
        vertical_rate: float = 0.0,
        on_ground: bool = False,
    ) -> None:
        self.callsign = callsign
        self.country = country
        self.velocity = velocity
        self.altitude = altitude
        self.vertical_rate = vertical_rate
        self.on_ground = on_ground

    @property
    def callsign(self) -> str:
        return self.__callsign

    @callsign.setter
    def callsign(self, value: str) -> None:
        if value is None:
            value = "Unknown"
        if not isinstance(value, str):
            raise TypeError("Позывной должен быть строкой")
        self.__callsign = value.strip() or "Unknown"

    @property
    def country(self) -> str:
        return self.__country

    @country.setter
    def country(self, value: str) -> None:
        if value is None:
            value = "Unknown"
        if not isinstance(value, str):
            raise TypeError("Страна регистрации должна быть строкой")
        self.__country = value.strip() or "Unknown"

    @property
    def velocity(self) -> float:
        return self.__velocity

    @velocity.setter
    def velocity(self, value: float) -> None:
        self.__velocity = self._validate_number(value, "Скорость")

    @property
    def altitude(self) -> float:
        return self.__altitude

    @altitude.setter
    def altitude(self, value: float) -> None:
        self.__altitude = self._validate_number(value, "Высота")

    @property
    def vertical_rate(self) -> float:
        return self.__vertical_rate

    @vertical_rate.setter
    def vertical_rate(self, value: float) -> None:
        self.__vertical_rate = self._validate_number(value, "Вертикальная скорость")

    @property
    def on_ground(self) -> bool:
        return self.__on_ground

    @on_ground.setter
    def on_ground(self, value: bool) -> None:
        self.__on_ground = bool(value)

    @staticmethod
    def _validate_number(value: "float | None", name: str) -> float:
        """None (нет данных от API) превращаем в 0.0, некорректный тип — ошибка."""
        if value is None:
            return 0.0
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"{name} должна быть числом")
        return float(value)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.altitude == other.altitude and self.velocity == other.velocity and self.callsign == other.callsign

    def __lt__(self, other: "Aeroplane") -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.altitude < other.altitude

    def __gt__(self, other: "Aeroplane") -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.altitude > other.altitude

    def is_faster_than(self, other: "Aeroplane") -> bool:
        """Сравнение двух самолётов по скорости."""
        return self.velocity > other.velocity

    def __str__(self) -> str:
        return (
            f"{self.callsign} ({self.country}) — скорость: {self.velocity:.1f} м/с, " f"высота: {self.altitude:.1f} м"
        )

    def to_dict(self) -> dict:
        """Словарь для сохранения в файл."""
        return {
            "callsign": self.callsign,
            "country": self.country,
            "velocity": self.velocity,
            "altitude": self.altitude,
            "vertical_rate": self.vertical_rate,
            "on_ground": self.on_ground,
        }

    @staticmethod
    def cast_to_object_list(data: list) -> "list[Aeroplane]":
        """Преобразует ответ OpenSky (states) в список объектов Aeroplane.

        Индексы строки states: 1 — позывной, 2 — страна, 8 — на земле,
        9 — скорость, 11 — вертикальная скорость, 13 — гео-высота.
        Строки с некорректными данными пропускаются.
        """
        aeroplanes: list[Aeroplane] = []
        for row in data:
            try:
                aeroplanes.append(
                    Aeroplane(
                        callsign=row[1],
                        country=row[2],
                        on_ground=row[8],
                        velocity=row[9],
                        vertical_rate=row[11],
                        altitude=row[13],
                    )
                )
            except (TypeError, ValueError, IndexError):
                continue
        return aeroplanes
