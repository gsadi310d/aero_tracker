import logging

import pytest

from src.decorators.log_decorator import log_calls


def test_log_calls_exists() -> None:
    """log_calls существует и вызываема."""
    assert callable(log_calls)


def test_log_calls_wraps_function() -> None:
    """Декоратор возвращает обёртку, которая не ломает результат."""

    @log_calls
    def add(a: int, b: int) -> int:
        return a + b

    assert add(2, 3) == 5


def test_log_calls_preserves_metadata() -> None:
    """functools.wraps сохраняет метаданные исходной функции."""

    @log_calls
    def noop() -> None:
        return None

    assert noop.__name__ == "noop"


def test_log_calls_writes_to_log(caplog: pytest.LogCaptureFixture) -> None:
    """Вызов функции попадает в лог с уровнем DEBUG."""
    with caplog.at_level(logging.DEBUG, logger="src.decorators.log_decorator"):

        @log_calls
        def noop() -> None:
            return None

        noop()

    messages = [record.message for record in caplog.records]
    assert any("noop" in msg and "выполнилась" in msg for msg in messages)
