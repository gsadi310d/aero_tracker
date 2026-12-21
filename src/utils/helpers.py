"""Переиспользуемые чистые функции."""


def greet(name: str) -> None:
    print(f"Hello, {name}!")


def safe_int(value: str, default: int = 0) -> int:
    """Приводит строку к int, при ошибке возвращает default."""
    try:
        return int(value)
    except (TypeError, ValueError):
        return default
