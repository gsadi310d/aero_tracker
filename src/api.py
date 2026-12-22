"""Модуль работы с внешними API: Nominatim и OpenSky."""
from abc import ABC, abstractmethod

import requests


class API(ABC):
    """Абстрактный класс для работы с внешними API-сервисами."""

    @abstractmethod
    def get_geo_coordinates(self, country: str) -> "list[float] | None":
        """Возвращает boundingbox страны (юг, север, запад, восток) или None."""

    @abstractmethod
    def get_aeroplanes(self, country: str) -> list:
        """Возвращает список самолётов в воздушном пространстве страны."""


class AeroplanesAPI(API):
    """Получает координаты стран и самолёты из внешних сервисов."""

    def __init__(self) -> None:
        self.openstreetmap_url = "https://nominatim.openstreetmap.org/search"
        self.opensky_url = "https://opensky-network.org/api/states/all"
        self.timeout = 10
        self.headers = {"User-Agent": "test-app/1.0"}

    def get_geo_coordinates(self, country: str) -> "list[float] | None":
        """Запрашивает boundingbox страны у Nominatim."""
        params = {"country": country, "format": "json", "limit": 1}
        try:
            response = requests.get(
                self.openstreetmap_url,
                params=params,
                headers=self.headers,
                timeout=self.timeout,
            )
            response.raise_for_status()
            data = response.json()
        except (requests.RequestException, ValueError):
            return None
        if not data:
            return None
        return data[0].get("boundingbox")

    def get_aeroplanes(self, country: str) -> list:
        """Запрашивает самолёты в границах страны у OpenSky."""
        coordinates = self.get_geo_coordinates(country)
        if coordinates is None:
            return []
        params = {
            "lamin": coordinates[0],
            "lamax": coordinates[1],
            "lomin": coordinates[2],
            "lomax": coordinates[3],
        }
        try:
            response = requests.get(self.opensky_url, params=params, timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
        except (requests.RequestException, ValueError):
            return []
        return data.get("states") or []
