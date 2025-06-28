from os import write


def format_film_md(film):
    title = film.get('name') or film.get('enName') or 'Без названия'
    year = str(film.get('year', 'неизвестен'))
    film_id = str(film.get('id'))
    url = f"https://www.kinopoisk.ru/film/{film_id}/" if film_id else ''

    genres = film.get('genres') or []
    genres_str = ', '.join(g.get('name', '') for g in genres) if genres else 'Жанры не указаны'

    description = film.get('description') or 'Описание отсутствует'
    if len(description) > 300:
        description = description[:297] + '...'

    rating = film.get('rating', {}).get('kp')
    rating_str = str(rating) if rating else 'нет данных'
    text = (
        f"<b>{title}</b> ({year})\n"
        f"Жанры: {genres_str}\n"
        f"Рейтинг Кинопоиска: {rating_str}\n"
        f"Описание: {description}\n"
        f'<a href="{url}">Подробнее на Кинопоиске</a>'
    )

    return text

