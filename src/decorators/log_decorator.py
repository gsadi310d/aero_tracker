"""Декоратор логирования вызовов."""

import functools
import logging
import time
from collections.abc import Callable
from typing import Any

logger = logging.getLogger(__name__)


def log_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Логирует имя функции, аргументы и время выполнения."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        logger.debug("%s выполнилась за %.3f с", func.__name__, elapsed)
        return result

    return wrapper
