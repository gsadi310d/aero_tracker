import pytest

from src.main import main, parse_args


def test_parse_args_defaults() -> None:
    """Без аргументов --verbose выключен."""
    args = parse_args([])
    assert args.verbose is False


def test_parse_args_verbose() -> None:
    """Флаг --verbose включается."""
    args = parse_args(["--verbose"])
    assert args.verbose is True


def test_parse_args_rejects_unknown(capsys: pytest.CaptureFixture[str]) -> None:
    """Неизвестный аргумент приводит к SystemExit с кодом 2."""
    with pytest.raises(SystemExit) as exc_info:
        parse_args(["--unknown"])

    assert exc_info.value.code == 2
    assert "unrecognized arguments" in capsys.readouterr().err


def test_main_returns_zero(capsys: pytest.CaptureFixture[str]) -> None:
    """main выполняется успешно и возвращает 0."""
    assert main([]) == 0

    captured = capsys.readouterr()
    assert "Hello, user!" in captured.out
