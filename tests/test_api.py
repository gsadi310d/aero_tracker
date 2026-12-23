"""Тесты API с моками: реальных запросов к сети нет."""

import pytest
import requests

from src.api import AeroplanesAPI


class FakeResponse:
    def __init__(self, payload):
        self._payload = payload

    def raise_for_status(self):
        pass

    def json(self):
        return self._payload


class FakeResponse429:
    """Ответ с 429 и заголовком Retry-After."""

    def __init__(self) -> None:
        self.status_code = 429
        self.headers = {"Retry-After": "2"}

    def raise_for_status(self) -> None:
        raise requests.HTTPError("429 Too Many Requests", response=self)

    def json(self) -> dict:
        return {}


def test_get_geo_coordinates(monkeypatch):
    monkeypatch.setattr(
        "src.api.requests.get",
        lambda *a, **kw: FakeResponse([{"boundingbox": ["40.0", "50.0", "-80.0", "-70.0"]}]),
    )
    api = AeroplanesAPI()
    assert api.get_geo_coordinates("Canada") == ["40.0", "50.0", "-80.0", "-70.0"]


def test_get_geo_coordinates_empty_country(monkeypatch):
    monkeypatch.setattr("src.api.requests.get", lambda *a, **kw: FakeResponse([]))
    assert AeroplanesAPI().get_geo_coordinates("Несуществующая") is None


def test_get_geo_coordinates_network_error(monkeypatch):
    def raise_error(*a, **kw):
        raise requests.RequestException("нет сети")

    monkeypatch.setattr("src.api.requests.get", raise_error)
    assert AeroplanesAPI().get_geo_coordinates("Canada") is None


def test_get_aeroplanes(monkeypatch, sample_states):
    def fake_get(url, params=None, headers=None, timeout=None):
        if "nominatim" in url:
            return FakeResponse([{"boundingbox": ["40.0", "50.0", "-80.0", "-70.0"]}])
        return FakeResponse({"time": 1700000000, "states": sample_states})

    monkeypatch.setattr("src.api.requests.get", fake_get)
    planes = AeroplanesAPI().get_aeroplanes("Canada")
    assert len(planes) == 4


def test_get_aeroplanes_unknown_country(monkeypatch):
    monkeypatch.setattr("src.api.requests.get", lambda *a, **kw: FakeResponse([]))
    assert AeroplanesAPI().get_aeroplanes("Несуществующая") == []


def test_get_aeroplanes_states_none(monkeypatch):
    def fake_get(url, params=None, headers=None, timeout=None):
        if "nominatim" in url:
            return FakeResponse([{"boundingbox": ["40", "50", "-80", "-70"]}])
        return FakeResponse({"time": 1700000000, "states": None})

    monkeypatch.setattr("src.api.requests.get", fake_get)
    assert AeroplanesAPI().get_aeroplanes("Canada") == []


def test_get_aeroplanes_http_error(monkeypatch):
    class ErrorResponse:
        def raise_for_status(self):
            raise requests.HTTPError("429 Too Many Requests")

        def json(self):
            return {}

    monkeypatch.setattr("src.api.requests.get", lambda *a, **kw: ErrorResponse())
    assert AeroplanesAPI().get_aeroplanes("Canada") == []


def test_abstract_class_cannot_be_instantiated():
    from src.api import API

    with pytest.raises(TypeError):
        API()  # type: ignore[abstract]


def test_geo_boundingbox_not_list(monkeypatch):
    monkeypatch.setattr("src.api.requests.get", lambda *a, **kw: FakeResponse([{"name": "Страна"}]))
    assert AeroplanesAPI().get_geo_coordinates("Canada") is None


def test_geo_item_not_dict(monkeypatch):
    monkeypatch.setattr("src.api.requests.get", lambda *a, **kw: FakeResponse([42]))
    assert AeroplanesAPI().get_geo_coordinates("Canada") is None


def test_get_aeroplanes_opensky_not_dict(monkeypatch):
    def fake_get(url, params=None, headers=None, timeout=None):
        if "nominatim" in url:
            return FakeResponse([{"boundingbox": ["40", "50", "-80", "-70"]}])
        return FakeResponse(["не словарь"])

    monkeypatch.setattr("src.api.requests.get", fake_get)
    assert AeroplanesAPI().get_aeroplanes("Canada") == []


def test_request_respects_retry_after(monkeypatch, capsys):
    api = AeroplanesAPI()
    calls = []

    def fake_sleep(seconds):
        calls.append(seconds)

    monkeypatch.setattr("src.api.time.sleep", fake_sleep)

    def fake_get(url, params=None, headers=None, timeout=None):
        if len(calls) == 0:
            return FakeResponse429()
        return FakeResponse([])

    monkeypatch.setattr("src.api.requests.get", fake_get)

    result = api.get_aeroplanes("Canada")

    assert result == []
    # пауза взята из Retry-After, а не из джиттера (джиттер даёт < 1.5)
    assert calls[0] == 2
