# Архитектура

## Схема

```
src/
├── main.py          точка входа: argparse, setup_logging, код возврата
├── constants.py     константы проекта
├── utils/           переиспользуемые функции
├── decorators/      логирование вызовов, retry
├── generators/      генераторы данных (dataclass + seed)
├── external_api/    обёртки над внешними API
└── log_config/      единая точка настройки логирования

tests/               pytest: conftest + по папке на модуль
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
