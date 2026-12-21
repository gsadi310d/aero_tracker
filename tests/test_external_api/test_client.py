"""Тесты каркаса клиента внешнего API."""

import logging

import pytest

from src.external_api.client import ApiClient, ApiConfig


def test_api_config_defaults() -> None:
    config = ApiConfig()

    assert config.base_url == "https://api.example.com"
    assert config.timeout == 30
    assert config.api_key == ""


def test_api_client_stores_config() -> None:
    config = ApiConfig(base_url="https://test.local", timeout=5, api_key="secret")

    client = ApiClient(config)

    assert client.config is config


def test_get_logs_request(caplog: pytest.LogCaptureFixture) -> None:
    client = ApiClient(ApiConfig(base_url="https://test.local"))

    with caplog.at_level(logging.DEBUG, logger="src.external_api.client"):
        with pytest.raises(NotImplementedError, match="Реализуйте под конкретный API"):
            client.get("/resource")

    assert "GET https://test.local/resource" in caplog.text
