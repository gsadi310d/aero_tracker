# Aero Tracker — трекер самолётов

Курсовой проект: программа собирает данные о самолётах, находящихся
в воздушном пространстве выбранной страны, через внешние API
и сохраняет их в JSON-файл.

**Источники данных:**

- [Nominatim](https://nominatim.org/release-docs/develop/api/Search/) — географические координаты (boundingbox) страны
- [OpenSky Network](https://openskynetwork.github.io/opensky-api/rest.html) — самолёты в заданных координатных границах

## Установка

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Запуск

```bash
make run
# или: python -m src.main
```

После запуска введите название страны — программа получит координаты,
запросит самолёты в воздушном пространстве, сохранит их в
`data/aeroplanes.json` и покажет: топ N по высоте (по убыванию),
фильтр по стране регистрации и выборку по диапазону высот.

## Тесты и проверки

```bash
make test       # pytest с покрытием (сейчас 100%)
make lint       # flake8 + isort --check-only + black --check
make type       # mypy
make check      # всё сразу (то же, что и в CI)
```

## Форматирование

```bash
make format     # isort + black — приводит код в порядок
make isort      # только сортировка импортов
```

## Структура

Смотри [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

Кратко:

- `src/api.py` — абстрактный класс `API` и коннектор `AeroplanesAPI` с ретраями и джиттером
- `src/aeroplane.py` — класс самолёта: валидация, сравнение по скорости и высоте
- `src/saver.py` — абстрактное хранилище `Saver` и реализация `JSONSaver`
- `src/utils.py` — сортировка (DESC и ASC), фильтрация, топ N, вывод
- `src/main.py` — консольное взаимодействие с пользователем
- `tests/` — тесты (сетевые вызовы замоканы, реальные запросы в тестах не выполняются)