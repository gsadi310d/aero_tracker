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
    monkeypatch.setattr(
        "src.api.requests.get",
        lambda *a, **kw: FakeResponse({"time": 1700000000, "states": None}),
    )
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
