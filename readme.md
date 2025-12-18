# Currency Rates Updater (Flask + Google Sheets)

Невеликий Flask-сервіс для оновлення курсів валют за вказаний період та запису їх у Google Sheet.  
Джерело курсів — публічне API Національного банку України (НБУ).

## Функціональність
- Отримання курсів валют (USD, EUR) з NBU API
- Оновлення даних за довільний період дат
- Запис результатів у Google Sheet
- Захист endpointʼу за допомогою API key
- Підтримка запуску локально та на хостингу
---


## Використані технології
- Python 3
- Flask
- requests
- gspread
- Google Sheets API
- Service Account
- python-dotenv
---


## Структура Google Sheet
Таблиця містить такі колонки:

| date | currency | rate |
|------|----------|------|
| 2023-01-02 | USD | 36.56 |
| 2023-01-02 | EUR | 38.90 |
---


## Авторизація
Endpoint захищений API key.

API key передається через HTTP header:
X-API-KEY: your_api_key

Для локального тестування дозволено передавати ключ також як query-параметр:
?api_key=your_api_key
---


## API Endpoint

### Оновлення курсів валют
**GET** `/update`

### Параметри:
- `update_from` — дата початку періоду (yyyy-mm-dd)
- `update_to` — дата кінця періоду (yyyy-mm-dd)

Якщо параметри не передані — використовується поточна дата.

### Приклад запиту (через браузер, dev-режим):
http://127.0.0.1:5000/update?api_key=secretkey123&update_from=2023-01-02&update_to=2023-01-08

### Приклад запиту (рекомендований спосіб):
GET /update?update_from=2023-01-02&update_to=2023-01-08
X-API-KEY: secretkey123
---

## Налаштування проєкту

### 1. Клонування репозиторію
```bash
git clone <repository_url>
cd currency-updater

2. Встановлення залежностей
pip install -r requirements.txt

3. Налаштування змінних середовища
Створити файл .env на основі .env.example:
API_KEY=secretkey123
GOOGLE_SHEET_NAME=Currency Rates

4. Google Sheets доступ
Створити Service Account у Google Cloud
Завантажити credentials.json
Надати доступ до Google Sheet:
service account email
credentials.json та .env не зберігаються у репозиторії

5. Запуск локально
python app.py
Сервер буде доступний за адресою:
http://127.0.0.1:5000


Примітки
Для доступу до Google Sheets використовується Service Account
Курси валют беруться з офіційного API НБУ
Архітектура дозволяє легко змінити джерело даних або сховище


Корисні посилання
NBU API: https://bank.gov.ua/ua/open-data/api-dev
Google Sheets API: https://developers.google.com/sheets/api





