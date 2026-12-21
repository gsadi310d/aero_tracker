"""Точка входа проекта."""

import argparse
import sys

from src.constants import APP_NAME
from src.log_config.config import setup_logging
from src.utils.helpers import greet

logger = setup_logging()


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog=APP_NAME)
    parser.add_argument("--verbose", action="store_true", help="подробное логирование")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    setup_logging(verbose=args.verbose)
    logger.info("Старт %s", APP_NAME)
    greet("user")
    logger.info("Готово")
    return 0


if __name__ == "__main__":
    sys.exit(main())
