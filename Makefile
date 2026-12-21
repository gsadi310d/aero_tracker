PYTHON ?= python3
POETRY_RUN = poetry run

.PHONY: install test lint type format isort check run clean

install:
	$(PYTHON) -m pip install -e ".[dev]"

test:
	$(POETRY_RUN) python3 -m pytest --cov=src --cov-report=term-missing

lint:
	$(PYTHON) -m flake8 src tests
	$(PYTHON) -m isort --check-only src tests
	$(PYTHON) -m black --check src tests

format:
	$(PYTHON) -m isort src tests
	$(PYTHON) -m black src tests

isort:
	$(PYTHON) -m isort src tests

type:
	$(PYTHON) -m mypy src

check: lint type test

run:
	$(PYTHON) -m src.main

clean:
	rm -rf .pytest_cache .mypy_cache .coverage htmlcov build dist *.egg-info
	find . -type d -name __pycache__ -exec rm -rf {} +

