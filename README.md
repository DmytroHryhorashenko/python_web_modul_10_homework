# Домашнє завдання #10 — Django (аналог quotes.toscrape.com)

Веб-сайт на Django з реєстрацією, цитатами, авторами, тегами, пагінацією та скрапінгом.

Попереднє ДЗ (#9): Scrapy + MongoDB у `main.py`, `quotes_toscrape/`, `hw-mongodb-rabbit/`.

## Структура

- `django_quotes/` — Django-проєкт (основне ДЗ #10)
- `main.py` — Scrapy-краулер (ДЗ #9)
- `hw-mongodb-rabbit/` — MongoDB, JSON-дані, RabbitMQ

## Django — швидкий старт

```bash
cd django_quotes
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # опційно
python manage.py runserver
```

Відкрийте http://127.0.0.1:8000/

### Наповнення бази

**Кнопка на сайті** (потрібен вхід): *Scrape quotes* або *Clear & scrape* на головній.

**Команда скрапінгу:**

```bash
python manage.py scrape_quotes
python manage.py scrape_quotes --clear
```

**Імпорт з JSON (після Scrapy з ДЗ #9):**

```bash
python manage.py load_json_data
python manage.py load_json_data --clear
```

**Міграція з MongoDB:**

```bash
python manage.py migrate_from_mongodb
python manage.py migrate_from_mongodb --clear
```

### PostgreSQL

За замовчуванням — SQLite (`django_quotes/db.sqlite3`). Для Postgres:

```bash
set USE_POSTGRES=true
set POSTGRES_DB=quotes_db
set POSTGRES_USER=postgres
set POSTGRES_PASSWORD=postgres
python manage.py migrate
```

Див. `django_quotes/.env.example`.

## Функціонал

| Функція | Доступ |
|--------|--------|
| Перегляд цитат, авторів, сторінки автора | Без входу |
| Реєстрація / вхід | `/register/`, `/login/` |
| Додати автора / цитату | Тільки після входу |
| Пошук за тегом (клік по тегу) | Без входу |
| Top Ten tags | Бічна панель |
| Пагінація Previous / Next | Без входу |
| Скрапінг quotes.toscrape.com | Кнопка або `scrape_quotes` |

## Scrapy + MongoDB (ДЗ #9)

```bash
pip install -r requirements.txt
pip install -r hw-mongodb-rabbit/requirements.txt
python main.py
cd hw-mongodb-rabbit && python load_data.py
```
