# Краткое описание

Python_BASIC_DIPLOMA — это дипломный проект, представляющий собой Telegram-бота для поиска фильмов.
Бот использует внешний API-сервис для получения информации о фильмах и позволяет пользователям быстро находить интересующие фильмы. 
В проекте реализована база данных для хранения истории запросов пользователей.
Для удобства взаимодействия с ботом применён интуитивно понятный интерфейс с помощью inline клавиатур.


### Как пользоваться

## Описания Команд

Start - Запускает бота(Активирует навигационное меню по боту)

### Кнопки:
- 🔎фильма/сериала - Поиск фильмов и сериалов
  - 🔎по названию - Поиск по названию
  - 🔎по жанру - поиск по жанру
- Просмотр истории - просмотр истории запросов

Запрос без параметров:

CURL GET https://api.kinopoisk.dev/v1.4/movie?limit=2&genres.name=%D0%BA%D0%BE%D0%BC%D0%B5%D0%B4%D0%B8%D1%8F

Пример ответ запроса:

    {
    "docs": [
        {
            "id": 8486267,
            "name": null,
            "alternativeName": "Vincent",
            "type": "movie",
            "typeNumber": 1,
            "year": 2024,
            "description": null,
            "shortDescription": null,
            "status": null,
            "rating": {
                "kp": 0,
                "imdb": 6.7,
                "filmCritics": 0,
                "russianFilmCritics": 0,
                "await": 0
            },
            "votes": {
                "kp": 8,
                "imdb": 101,
                "filmCritics": 0,
                "russianFilmCritics": 0,
                "await": 0
            },
            "movieLength": 92,
            "totalSeriesLength": null,
            "seriesLength": null,
            "ratingMpaa": null,
            "ageRating": null,
            "genres": [
                {
                    "name": "ужасы"
                },
                {
                    "name": "фэнтези"
                },
                {
                    "name": "комедия"
                }
            ],
            "countries": [
                {
                    "name": "Австралия"
                }
            ],
            "isSeries": false,
            "ticketsOnSale": false
        },
        {
            "id": 8486268,
            "name": null,
            "alternativeName": "Nuked",
            "type": "movie",
            "typeNumber": 1


# Структура проекта


Python_BASIC_DIPLOMA/
- api/
  - init.py
  - api.py
  - movie_formatter.py
- database/
  - init.py
  - db.py
- handlers/
  - init.py
  - start_handler
  - callback_handlers
  - search_name_handlers
  - search_genre_handlers
- keyboards/
  - inline/
    - init.py
    - keyboards.py
  - init.py
- cod_bod.py
- loader.py
- main.py

# Установка

1. Клонируйте репозиторий:
    - git clone https://gitlab.skillbox.ru/igor_viktorovich/python_basic_diploma
2. Перейдите в папку проекта:
    - cd Python_BASIC_DIPLOMA
3. Создайте и активируйте виртуальное окружение (рекомендуется):
    - python -m venv venv
    - source venv/bin/activate  # Linux/Mac
    - venv\Scripts\activate     # Windows
4. Установите зависимости: через файл requirements.txt




