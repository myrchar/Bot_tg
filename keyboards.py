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
    btn3 = types.InlineKeyboardButton("по названию", callback_data='btn3')
    btn4 = types.InlineKeyboardButton("по рейтингу", callback_data='btn4')
    markup.row(btn3, btn4)
    btn5 = types.InlineKeyboardButton("низким бюджетом", callback_data='btn5')
    btn6 = types.InlineKeyboardButton("высоким бюджетом", callback_data='btn6')
    markup.row( btn5, btn6)
    return markup


def get_inline_keyboard_genres():
    markup = types.InlineKeyboardMarkup(row_width=3)
    buttons = [types.InlineKeyboardButton(text=genre, callback_data=f'genre_{genre}') for genre, i in genres_film.items()]
    rows = [buttons[i:i + 3] for i in range(0, len(buttons), 3)]

    for row in rows:
        markup.row(*row)

    return markup