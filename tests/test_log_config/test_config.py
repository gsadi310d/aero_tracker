from src.log_config.config import setup_logging


def test_setup_logging_verbose() -> None:
    logger = setup_logging(verbose=True)
    assert logger is not None
