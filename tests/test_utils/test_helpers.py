import pytest

from src.utils.helpers import greet, safe_int


def test_greet_prints_name(capsys: pytest.CaptureFixture[str]) -> None:
    """greet выводит приветствие с именем в stdout."""
    greet("Алиса")

    captured = capsys.readouterr()
    assert captured.out == "Hello, Алиса!\n"


def test_safe_int_parses_valid_string() -> None:
    """Строка с числом приводится к int."""
    assert safe_int("42") == 42
    assert safe_int("-7") == -7


def test_safe_int_invalid_string_returns_default() -> None:
    """Нечисловая строка возвращает default."""
    assert safe_int("abc") == 0
    assert safe_int("abc", default=99) == 99


def test_safe_int_none_returns_default() -> None:
    """None (TypeError) тоже ловится и возвращает default."""
    assert safe_int(None) == 0  # type: ignore[arg-type]
