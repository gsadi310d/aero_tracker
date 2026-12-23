"""Тесты функций фильтрации и сортировки."""

import pytest

from src.aeroplane import Aeroplane
from src.utils import (
    filter_aeroplanes,
    get_aeroplanes_by_altitude,
    get_top_aeroplanes,
    print_aeroplanes,
    sort_aeroplanes,
    sort_aeroplanes_ascending,
)


@pytest.fixture
def planes():
    return [
        Aeroplane("A1", "United States", 200.0, 5000.0),
        Aeroplane("B2", "Canada", 250.0, 11000.0),
        Aeroplane("C3", "Germany", 220.0, 8000.0),
    ]


def test_sort_desc(planes):
    sorted_desc = sort_aeroplanes(planes)
    assert [p.callsign for p in sorted_desc] == ["B2", "C3", "A1"]


def test_top(planes):
    assert len(get_top_aeroplanes(planes, 2)) == 2
    assert len(get_top_aeroplanes(planes, 100)) == 3
    assert get_top_aeroplanes(planes, 0) == []


def test_filter_by_country(planes):
    filtered = filter_aeroplanes(planes, "canada, germany")
    assert [p.callsign for p in filtered] == ["B2", "C3"]


def test_filter_empty_words(planes):
    assert filter_aeroplanes(planes, "") == planes
    assert filter_aeroplanes(planes, "   ") == planes


def test_filter_no_match(planes):
    assert filter_aeroplanes(planes, "France") == []


def test_altitude_range(planes):
    ranged = get_aeroplanes_by_altitude(planes, 6000.0, 10000.0)
    assert [p.callsign for p in ranged] == ["C3"]


def test_print_empty(capsys):
    print_aeroplanes([])
    assert "нет" in capsys.readouterr().out


def test_print_planes(capsys, planes):
    print_aeroplanes(planes)
    out = capsys.readouterr().out
    assert "A1" in out and "1." in out


def test_sort_asc(planes):
    sorted_asc = sort_aeroplanes_ascending(planes)
    assert [p.callsign for p in sorted_asc] == ["A1", "C3", "B2"]
