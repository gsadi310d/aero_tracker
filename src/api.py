"""Модуль работы с внешними API: Nominatim и OpenSky."""

import random
import time
from abc import ABC, abstractmethod
from typing import Any

import requests

from src.constants import NOMINATIM_URL, OPENSKY_URL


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
        self.openstreetmap_url = NOMINATIM_URL
        self.opensky_url = OPENSKY_URL
        self.timeout = 10
        self.max_retries = 3
        self.headers = {"User-Agent": "aero_tracker/1.0 (student course project)"}

    def get_geo_coordinates(self, country: str) -> "list[str] | None":
        """Запрашивает boundingbox страны у Nominatim."""
        params: dict[str, str] = {"q": country, "format": "jsonv2", "limit": "1"}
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
        data = self.__request(self.opensky_url, params=params, headers=self.headers)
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
            except (requests.RequestException, ValueError) as exc:
                if attempt == self.max_retries:
                    return None
                pause = random.uniform(0.5, 1.5) * attempt
                if (
                    isinstance(exc, requests.HTTPError)
                    and exc.response is not None
                    and exc.response.status_code == 429
                ):
                    retry_after = exc.response.headers.get("Retry-After", "")
                    if retry_after.isdigit():
                        pause = min(float(retry_after), self.timeout * 2)
                time.sleep(pause)

        return None  # pragma: no cover - цикл всегда завершается внутри
