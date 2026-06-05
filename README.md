# FIFA World Cup Analytics Project

Учебный Python-проект для GitHub: анализ истории мужских чемпионатов мира FIFA с 1930 по 2022 год.

## Цель проекта

Показать базовые навыки Python для Data/BI/Analytics:

- загрузка открытых данных из GitHub;
- проверка качества данных;
- очистка и подготовка датасетов;
- расчёт бизнес/спортивных метрик;
- визуализация трендов;
- оформление проекта как GitHub portfolio project.

## Источник данных

Используется открытая база данных [`jfjelstul/worldcup`](https://github.com/jfjelstul/worldcup):

- `tournaments.csv` — турниры;
- `matches.csv` — матчи;
- `goals.csv` — голы;
- `bookings.csv` — карточки;
- `penalty_kicks.csv` — пенальти в сериях;
- `teams.csv` — команды и конфедерации.

Проект фильтрует только мужские турниры FIFA World Cup.

## Структура проекта

```text
world-cup-analytics/
├── data/
│   ├── raw/                 # исходные CSV-файлы
│   └── processed/           # готовые аналитические таблицы
├── reports/
│   ├── figures/             # графики PNG
│   ├── sql_results/          # результаты SQL-запросов
│   ├── SUMMARY.md            # краткие выводы анализа
│   ├── SQL_REPORT.md         # отчёт по SQLite/SQL части
│   └── data_quality_report.md
├── sql_queries/              # reusable SQL-запросы
├── database/                 # SQLite база данных
├── tests/                    # pytest-тесты
├── src/
│   ├── download_data.py      # загрузка данных
│   ├── analyze_worldcup.py   # расчёт метрик и графиков
│   ├── build_sqlite_db.py    # загрузка processed CSV в SQLite + SQL queries
│   └── utils.py              # вспомогательные функции
├── requirements.txt
└── README.md
```

## Как запустить

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/download_data.py
python src/analyze_worldcup.py
python src/build_sqlite_db.py
python -m pytest tests/ -q
```

После запуска появятся:

- очищенные таблицы в `data/processed/`;
- SQLite база в `database/worldcup.sqlite`;
- SQL-запросы в `sql_queries/`;
- результаты SQL-запросов в `reports/sql_results/`;
- отчёты в `reports/`;
- графики в `reports/figures/`.

## Главные метрики

Проект считает:

- количество турниров;
- количество матчей;
- количество голов;
- средние голы за матч;
- команды-чемпионы и количество титулов;
- топ команд по победам;
- топ команд по голам;
- динамику голов по годам;
- преимущество хозяев;
- самые результативные матчи;
- карточки и серии пенальти;
- загрузку готовых таблиц в SQLite;
- reusable SQL-запросы для BI/reporting datasets.

## Почему это хороший первый проект для GitHub

Этот проект похож на формат учебных проектов Яндекс Практикума по Python для анализа данных:

1. Есть реальный датасет.
2. Есть проверка данных.
3. Есть очистка и подготовка.
4. Есть метрики и визуализации.
5. Есть итоговые выводы простым языком.
6. Есть структура репозитория, понятная рекрутеру.

## Краткий вывод

Чемпионаты мира становятся крупнее по числу команд и матчей, но средняя результативность после ранних турниров стабилизировалась. Исторически доминируют несколько стран, а статус хозяина турнира даёт заметное, но не гарантированное преимущество.
