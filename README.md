# 🌤 Weather App

Django-приложение для просмотра погоды с интеграцией WeatherAPI и голосовым поиском через Google Speech-to-Text.

## Стек

- Python 3.13 / Django 5.x
- WeatherAPI (прогноз на 14 дней)
- Google Speech-to-Text API (голосовой ввод города)
- HTMX (динамическое обновление без перезагрузки страницы)

## Функции

- 🔍 Поиск погоды по городу с автодополнением
- 📅 Прогноз на 14 дней
- 🎙 Голосовой ввод города (Speech-to-Text)
- 🌐 Локализация на русский язык

## Запуск

```bash
# 1. Клонировать репозиторий
git clone https://github.com/bolsunbek/weather-app.git
cd weather-app

# 2. Создать виртуальное окружение
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Установить зависимости
pip install -r weather/requirements.txt

# 4. Создать .env файл (скопировать из примера)
cp .env.example .env
# Заполнить .env своими ключами

# 5. Применить миграции и запустить
cd weather
python manage.py migrate
python manage.py runserver
```

## Переменные окружения

Скопируй `.env.example` → `.env` и заполни:

| Переменная | Описание |
|---|---|
| `WEATHER_API_KEY` | Ключ WeatherAPI (бесплатно на weatherapi.com) |
| `GOOGLE_SPEECH_API_KEY` | Ключ Google Speech-to-Text API |
| `SECRET_KEY` | Django secret key |
