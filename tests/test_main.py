"""Тесты user_interaction: ввод подменяется, API — мок."""

import pytest

from src.main import user_interaction


@pytest.fixture
def states():
    return [
        [
            "a4cf18",
            "UAL1621",
            "United States",
            None,
            1,
            -112.0,
            33.0,
            8000.0,
            False,
            268.79,
            55.0,
            -6.5,
            None,
            8247.0,
            None,
            False,
            0,
            0,
        ],
        [
            "c0ffee",
            "RCAF01",
            "Canada",
            None,
            1,
            -75.0,
            45.0,
            11000.0,
            False,
            230.0,
            90.0,
            0.0,
            None,
            11582.0,
            None,
            False,
            0,
            0,
        ],
    ]


def run_interaction(monkeypatch, inputs, states_data, tmp_path):
    monkeypatch.setattr("builtins.input", lambda *_: inputs.pop(0))
    monkeypatch.setattr("src.main.AeroplanesAPI", lambda: FakeAPI(states_data))
    monkeypatch.setattr("src.main.JSONSaver", lambda: FakeSaver(tmp_path))
    user_interaction()


class FakeAPI:
    def __init__(self, states_data):
        self._states = states_data

    def get_aeroplanes(self, country):
        return self._states


class FakeSaver:
    def __init__(self, tmp_path):
        self.saved = []

    def add_aeroplane(self, plane):
        self.saved.append(plane)


def test_full_scenario(monkeypatch, capsys, tmp_path, states):
    inputs = ["Canada", "2", "Canada", "5000, 12000"]
    run_interaction(monkeypatch, inputs, states, tmp_path)
    out = capsys.readouterr().out
    assert "Топ 2" in out
    assert "RCAF01" in out  # выше, первый в топе DESC
    assert "UAL1621" in out  # в фильтре и в диапазоне


def test_empty_country(monkeypatch, capsys, tmp_path, states):
    run_interaction(monkeypatch, [""], states, tmp_path)
    assert "не может быть пустым" in capsys.readouterr().out


def test_no_data(monkeypatch, capsys, tmp_path):
    run_interaction(monkeypatch, ["Canada"], [], tmp_path)
    assert "Не удалось получить данные" in capsys.readouterr().out


def test_top_not_number(monkeypatch, capsys, tmp_path, states):
    inputs = ["Canada", "два", "", ""]
    run_interaction(monkeypatch, inputs, states, tmp_path)
    out = capsys.readouterr().out
    assert "введено не число" in out


def test_altitude_range_wrong_format(monkeypatch, capsys, tmp_path, states):
    inputs = ["Canada", "2", "", "ноль, двенадцать"]
    run_interaction(monkeypatch, inputs, states, tmp_path)
    assert "нужен формат" in capsys.readouterr().out


def test_no_planes_after_cast(monkeypatch, capsys, tmp_path):
    # states есть, но все строки невалидны — в объекты не превращается никто
    broken_states = [["x"], 42]
    run_interaction(monkeypatch, ["Canada"], broken_states, tmp_path)
    assert "нет самолётов" in capsys.readouterr().out


def test_top_zero(monkeypatch, capsys, tmp_path, states):
    inputs = ["Canada", "0", "", ""]
    run_interaction(monkeypatch, inputs, states, tmp_path)
    assert "должно быть положительным" in capsys.readouterr().out
