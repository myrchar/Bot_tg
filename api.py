import requests
from dotenv import load_dotenv
import os
import logging

# Настраиваем логирование
logging.basicConfig(
    level=logging.WARNING,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Загружаем переменные окружения
load_dotenv()

# Проверяем наличие API ключа
API_KEY = os.getenv("API_KEY")
if not API_KEY:
    logging.critical("API ключ не найден! Проверьте файл.env")
    raise ValueError("API ключ не найден")


def search_movies(query, limit=10, genre=None):
    base_url = "https://api.kinopoisk.dev/v1/movie"
    headers = {
        'X-API-KEY': API_KEY,
        'accept': 'application/json'
    }
    params = {
        'query': query,
        'limit': limit
    }

    # Добавляем жанр в параметры запроса, если он указан
    if genre:
        params['genre'] = genre

    try:
        response = requests.get(base_url, headers=headers, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as http_err:
        logging.error(f"HTTP ошибка: {http_err}")
        logging.error(f"Ответ сервера: {response.text}")
        return None
    except requests.exceptions.RequestException as err:
        logging.error(f"Ошибка запроса: {err}")
        return None
    except Exception as e:
        logging.error(f"Непредвиденная ошибка: {e}")
        return None


def get_movie_details(movie_id):
    base_url = f"https://api.kinopoisk.dev/v1/movie/{movie_id}"
    headers = {
        'X-API-KEY': API_KEY,
        'accept': 'application/json'
    }

    try:
        response = requests.get(base_url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as http_err:
        logging.error(f"HTTP ошибка: {http_err}")
        return None
    except requests.exceptions.RequestException as err:
        logging.error(f"Ошибка запроса: {err}")
        return None
    except Exception as e:
        logging.error(f"Непредвиденная ошибка: {e}")
        return None


# Пример использования:
try:
    # Поиск без указания жанра
    results = search_movies("Матрица")

    # Поиск с указанием жанра
    # results = search_movies("Матрица", genre="фантастика")

    if results:
        print(results)
    else:
        print("Не удалось получить данные")
except Exception as e:
    print(f"Произошла ошибка: {e}")