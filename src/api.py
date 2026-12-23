"""Модуль работы с внешними API: Nominatim и OpenSky."""

import random
import time
from abc import ABC, abstractmethod
from typing import Any

import requests


class API(ABC):
    """Абстрактный класс для работы с внешними API-сервисами."""

    @abstractmethod
    def get_geo_coordinates(self, country: str) -> "list[str] | None":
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
        self.max_retries = 3
        self.headers = {"User-Agent": "test-app/1.0"}

    def get_geo_coordinates(self, country: str) -> "list[str] | None":
        """Запрашивает boundingbox страны у Nominatim."""
        params: dict[str, str] = {"country": country, "format": "json", "limit": "1"}
        data = self.__request(self.openstreetmap_url, params=params, headers=self.headers)
        if not isinstance(data, list) or not data:
            return None
        first_item = data[0]
        if not isinstance(first_item, dict):
            return None
        coordinates = first_item.get("boundingbox")
        if not isinstance(coordinates, list):
            return None
        return [str(item) for item in coordinates]

    def get_aeroplanes(self, country: str) -> list:
        """Запрашивает самолёты в границах страны у OpenSky."""
        coordinates = self.get_geo_coordinates(country)
        if coordinates is None:
            return []
        params: dict[str, str] = {
            "lamin": coordinates[0],
            "lamax": coordinates[1],
            "lomin": coordinates[2],
            "lomax": coordinates[3],
        }
        data = self.__request(self.opensky_url, params=params)
        if not isinstance(data, dict):
            return []
        states = data.get("states")
        if not isinstance(states, list):
            return []
        return states

    def __request(
        self,
        url: str,
        params: dict[str, str],
        headers: "dict[str, str] | None" = None,
    ) -> Any:
        """Запрос с ретраями: на каждой попытке пауза с джиттером."""
        for attempt in range(1, self.max_retries + 1):
            try:
                response = requests.get(url, params=params, headers=headers, timeout=self.timeout)
                response.raise_for_status()
                return response.json()
            except (requests.RequestException, ValueError):
                if attempt == self.max_retries:
                    return None
                time.sleep(random.uniform(0.5, 1.5) * attempt)
        return None  # pragma: no cover - цикл всегда завершается внутри
