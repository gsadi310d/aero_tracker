"""Каркас клиента внешнего API."""

import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class ApiConfig:
    base_url: str = "https://api.example.com"
    timeout: int = 30
    api_key: str = ""


class ApiClient:
    """Обёртка над HTTP-клиентом: точка расширения под конкретный API."""

    def __init__(self, config: ApiConfig) -> None:
        self.config = config

    def get(self, path: str) -> dict:
        logger.debug("GET %s%s", self.config.base_url, path)
        # Здесь подключается requests/httpx — каркас готов к расширению.
        raise NotImplementedError("Реализуйте под конкретный API")
