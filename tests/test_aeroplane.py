"""Тесты класса Aeroplane."""

import pytest

from src.aeroplane import Aeroplane


@pytest.fixture
def plane_fast():
    return Aeroplane("UAL1621", "United States", 268.79, 8247.0, -6.5, False)


@pytest.fixture
def plane_high():
    return Aeroplane("RCAF01", "Canada", 230.0, 11582.0, 0.0, False)


def test_attributes(plane_fast):
    assert plane_fast.callsign == "UAL1621"
    assert plane_fast.country == "United States"
    assert plane_fast.velocity == 268.79
    assert plane_fast.altitude == 8247.0
    assert plane_fast.vertical_rate == -6.5
    assert plane_fast.on_ground is False


def test_none_fields_become_defaults():
    plane = Aeroplane(None, None, None, None, None, None)
    assert plane.callsign == "Unknown"
    assert plane.country == "Unknown"
    assert plane.velocity == 0.0
    assert plane.altitude == 0.0


def test_wrong_types_raise():
    with pytest.raises(TypeError):
        Aeroplane(["a"], "US", 100.0, 1000.0)
    with pytest.raises(TypeError):
        Aeroplane("ABC", "US", "быстрый", 1000.0)
    with pytest.raises(TypeError):
        Aeroplane("ABC", "US", 100.0, "высоко")


def test_empty_callsign_becomes_unknown():
    plane = Aeroplane("   ", "Canada", 100.0, 1000.0)
    assert plane.callsign == "Unknown"


def test_equality(plane_fast):
    same = Aeroplane("UAL1621", "United States", 268.79, 8247.0)
    assert plane_fast == same
    assert plane_fast != plane_high
    assert (plane_fast == "не самолёт") is False


def test_compare_by_altitude(plane_fast, plane_high):
    assert plane_high > plane_fast
    assert plane_fast < plane_high


def test_is_faster_than(plane_fast, plane_high):
    assert plane_fast.is_faster_than(plane_high)
    assert not plane_high.is_faster_than(plane_fast)


def test_str(plane_fast):
    assert "UAL1621" in str(plane_fast)
    assert "268.8" in str(plane_fast)


def test_to_dict(plane_fast):
    data = plane_fast.to_dict()
    assert data["callsign"] == "UAL1621"
    assert data["altitude"] == 8247.0


def test_cast_to_object_list(sample_states):
    planes = Aeroplane.cast_to_object_list(sample_states)
    assert len(planes) == 3  # сломанная строка пропущена
    assert planes[0].callsign == "UAL1621"
    assert planes[2].velocity == 0.0  # None -> 0.0
    assert planes[2].on_ground is True


def test_cast_to_object_list_empty():
    assert Aeroplane.cast_to_object_list([]) == []


def test_compare_with_stranger_type(plane_fast):
    with pytest.raises(TypeError):
        plane_fast < "не самолёт"
    with pytest.raises(TypeError):
        plane_fast > 42


def test_wrong_country_type():
    with pytest.raises(TypeError):
        Aeroplane("ABC", ["США"], 100.0, 1000.0)
