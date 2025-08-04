# Краткое описание

Python_BASIC_DIPLOMA — это дипломный проект, представляющий собой Telegram-бота для поиска фильмов.
Бот использует внешний API-сервис для получения информации о фильмах и позволяет пользователям быстро находить интересующие фильмы. 
В проекте реализована база данных для хранения истории запросов пользователей.
Для удобства взаимодействия с ботом применён интуитивно понятный интерфейс с помощью inline клавиатур.


# Cтруктура проекта


Python_BASIC_DIPLOMA/
- api/
  - init.py
  - api.py
  - movie_formatter.py
- database/
  - init.py
  - db.py
- keyboards
  - inline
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
4. Установите зависимости:
    - pip install pyTelegramBotAPI
    - pip install requests
    - pip install python-dotenv


