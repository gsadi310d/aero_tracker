"""Тесты JSONSaver (файлы — во временной директории)."""

import json

import pytest

from src.aeroplane import Aeroplane
from src.saver import JSONSaver, Saver


@pytest.fixture
def saver(tmp_path):
    return JSONSaver(filename=str(tmp_path / "aeroplanes.json"))


def test_abstract_saver():
    with pytest.raises(TypeError):
        Saver()  # type: ignore[abstract]


def test_add_and_read_file(saver):
    plane = Aeroplane("UAL1621", "United States", 268.79, 8247.0)
    saver.add_aeroplane(plane)
    with open(saver._JSONSaver__filename, encoding="utf-8") as file:
        data = json.load(file)
    assert data[0]["callsign"] == "UAL1621"


def test_no_duplicates(saver):
    plane = Aeroplane("UAL1621", "United States", 268.79, 8247.0)
    saver.add_aeroplane(plane)
    saver.add_aeroplane(plane)
    assert len(saver.get_aeroplanes_by_criteria()) == 1


def test_get_by_criteria(saver):
    saver.add_aeroplane(Aeroplane("UAL1621", "United States", 268.79, 8247.0))
    saver.add_aeroplane(Aeroplane("RCAF01", "Canada", 230.0, 11582.0))
    by_country = saver.get_aeroplanes_by_criteria(country="Canada")
    assert len(by_country) == 1 and by_country[0]["callsign"] == "RCAF01"
    by_altitude = saver.get_aeroplanes_by_criteria(min_altitude=9000.0)
    assert len(by_altitude) == 1 and by_altitude[0]["callsign"] == "RCAF01"
    ranged = saver.get_aeroplanes_by_criteria(min_altitude=8000.0, max_altitude=11000.0)
    assert len(ranged) == 1 and ranged[0]["callsign"] == "UAL1621"


def test_delete(saver):
    plane = Aeroplane("UAL1621", "United States", 268.79, 8247.0)
    saver.add_aeroplane(plane)
    saver.delete_aeroplane(plane)
    assert saver.get_aeroplanes_by_criteria() == []


def test_corrupt_file(tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text("не json", encoding="utf-8")
    saver = JSONSaver(filename=str(bad))
    assert saver.get_aeroplanes_by_criteria() == []


def test_stub_methods(saver):
    saver.connect()
    saver.create_table()


def test_file_not_list(tmp_path):
    bad = tmp_path / "not_list.json"
    bad.write_text('{"time": 1}', encoding="utf-8")
    saver = JSONSaver(filename=str(bad))
    assert saver.get_aeroplanes_by_criteria() == []


def test_save_oserror(saver, monkeypatch, capsys):
    plane = Aeroplane("UAL1621", "United States", 268.79, 8247.0)

    def raise_oserror(*a, **kw):
        raise OSError("диск переполнен")

    monkeypatch.setattr("src.saver.json.dump", raise_oserror)
    saver.add_aeroplane(plane)
    assert "Не удалось сохранить" in capsys.readouterr().out
