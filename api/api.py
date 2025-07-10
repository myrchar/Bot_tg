from math import gamma
from .movie_formatter import format_film_md
import requests
import json
from urllib.parse import urlencode
from dotenv import load_dotenv
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(script_dir, '..', '.env')
load_dotenv(env_path)
API_KEY = os.getenv("API_KEY")
BASE_URL = 'https://api.kinopoisk.dev/v1.4/movie'

headers = {
    'accept': 'application/json',
    'X-API-KEY': API_KEY
}


def search_films_by_genre(genre: str, limit: int = 5):
    params = {

        "limit": limit,
         "genres.name": genre
    }

    url = f"{BASE_URL}?{urlencode(params)}"
    print(url)
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    data = response.json()
    films = data.get('docs', [])
    return films


def search_films_by_title(name: str, limit: int = 5):
    params = {
        'limit': limit,
        'query': name
    }
    url = f"{BASE_URL}/search?{urlencode(params)}"
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    data = response.json()
    films = data.get('docs', [])
    return films