# Архитектура

## Схема

```
aero_tracker/
├── src/
│   ├── __init__.py
│   ├── api.py            # абстрактный API + AeroplanesAPI
│   ├── aeroplane.py      # класс Aeroplane
│   ├── saver.py          # абстрактный Saver + JSONSaver
│   ├── utils.py          # фильтрация, сортировка, вывод
│   └── main.py           # user_interaction
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_api.py
│   ├── test_aeroplane.py
│   ├── test_saver.py
│   ├── test_utils.py
│   └── test_main.py
├── data/                 # здесь появится aeroplanes.json
├── pyproject.toml
└── Makefile
```

## Таблица модулей

| Модуль           | Ответственность                        | Зависимости        |
|------------------|----------------------------------------|--------------------|
| main             | CLI, сборка и запуск                   | utils, log_config  |
| utils            | чистые функции без побочных эффектов   | —                  |
| decorators       | log\_calls (таймер + логирование)      | log_config         |
| generators       | детерминированные данные для тестов    | utils              |
| external\_api    | ApiClient с config-датаклассом         | utils, log_config  |
| log_config       | setup logging (verbose)                | —                  |


## Принципы

- Код в src/, тесты в tests/, импорт через пакет (from src.utils import ...).
- Логи — через setup_logging, а не print.
- Каждый модуль проверяется своим тестом: tests/test_<модуль>/.
