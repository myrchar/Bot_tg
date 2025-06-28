from telebot import types

genres_film = {
        'Фантастика': 'Sci-Fi',
        'Комедия': 'Comedy',
        'Триллер': 'Thriller',
        'Драма': 'Drama',
        'Боевик': 'Action',
        'Ужасы': 'Horror',
        'Фэнтези': 'Fantasy',
        'Детектив': 'Mystery',
        'Мюзикл': 'Musical',
        'Криминал': 'Crime',
        'Документальный': 'Documentary',
        'Семейный': 'Family',
        'Мультфильм': 'Animation',
        'Детский': 'Children',
        'Мелодрама': 'Romance',
        'Исторический': 'History',
        'Вестерн': 'Western',
        'Военный': 'War',
        'Реалити-шоу': 'Reality',
        'Музыка': 'Music',
        'Биография': 'Biography',
        'Новости': 'News'
    }

def get_inline_keyboard():
    markup = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton("🔎фильма/сериала", callback_data='btn1')
    btn2 = types.InlineKeyboardButton("Просмотр истории", callback_data='btn2')
    markup.add(btn1, btn2)
    return markup


def get_inline_keyboard_mine():
    markup = types.InlineKeyboardMarkup()
    btn3 = types.InlineKeyboardButton("🔎по названию", callback_data='btn3')
    btn4 = types.InlineKeyboardButton("🔎по жанру", callback_data='btn4')
    markup.row(btn3, btn4)
    # btn5 = types.InlineKeyboardButton("низким бюджетом", callback_data='btn5')
    # btn6 = types.InlineKeyboardButton("высоким бюджетом", callback_data='btn6')
    # markup.row( btn5, btn6)
    return markup


def get_inline_keyboard_genres():
    markup = types.InlineKeyboardMarkup(row_width=3)
    buttons = [types.InlineKeyboardButton(text=genre, callback_data=f'genre_{genre}') for genre, i in genres_film.items()]
    rows = [buttons[i:i + 3] for i in range(0, len(buttons), 3)]

    for row in rows:
        markup.row(*row)

    return markup


def make_paginator(current_page, total_pages, prefix='page:'):
    markup = types.InlineKeyboardMarkup(row_width=3)

    # Кнопка "Назад" (если есть предыдущая страница)
    if current_page > 1:
        back_button = types.InlineKeyboardButton(
            text='⬅️ Назад',
            callback_data=f'{prefix}{current_page - 1}'
        )
    else:
        # Заглушка — пустой текст, чтобы кнопка не была пустой
        back_button = types.InlineKeyboardButton(
            text=' ',
            callback_data='ignore'
        )

    # Кнопка с текущей страницей (неактивная, callback_data не обрабатываем)
    current_button = types.InlineKeyboardButton(
        text=f'{current_page} / {total_pages}',
        callback_data='ignore'
    )

    # Кнопка "Вперёд" (если есть следующая страница)
    if current_page < total_pages:
        next_button = types.InlineKeyboardButton(
            text='Вперёд ➡️',
            callback_data=f'{prefix}{current_page + 1}'
        )
    else:
        next_button = types.InlineKeyboardButton(
            text=' ',
            callback_data='ignore'
        )

    # Добавляем кнопки в разметку
    markup.add(back_button, current_button, next_button)

    return markup