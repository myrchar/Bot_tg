from api import search_films_by_title, search_films_by_genre, format_film_md
from keyboards import make_paginator, get_inline_keyboard_genres
from database import add_request, get_history
from datetime import datetime

user_inputs = {}
user_films = {}

def register_search_genre_handlers(bot):
    @bot.callback_query_handler(func=lambda callback_query: callback_query.data == 'btn4')
    def handle_bat4(callback_query):
        markup_2 = get_inline_keyboard_genres()
        bot.send_message(callback_query.message.chat.id, "Выберите жанр фильма:", reply_markup=markup_2)

        chat_id = callback_query.from_user.id
        date_request = datetime.now().strftime('%Y-%m-%d %H:%M:%S')  # текущая дата и время
        add_request(chat_id, "🔎по жанру", date_request)


    @bot.callback_query_handler(func=lambda call: call.data.startswith("genre_"))
    def handle_genre_selection(call):
        genre = call.data.split("_", 1)[1]
        chat_id = call.message.chat.id

        user_inputs[chat_id] = {'genre': genre.lower()}
        bot.delete_message(chat_id=chat_id, message_id=call.message.message_id)
        # bot.answer_callback_query(call.id, text=f"Вы выбрали жанр: {genre}")
        bot.send_message(chat_id, f"Жанр '{genre.lower()}' сохранён.")
        msg = bot.send_message(call.message.chat.id, "Введите количество вариантов:")
        bot.register_next_step_handler(msg, process_search_input_2, msg.message_id, chat_id)



    def process_search_input_2(message, invite_message_id, chat_id):

        number = int(message.text.strip())
        if not 1 <= number <= 100:
            raise ValueError("Количество должно быть от 1 до 100")

        user_inputs[chat_id]['count'] = number


        bot.delete_message(message.chat.id, invite_message_id)
        bot.delete_message(message.chat.id, message.message_id)
        bot.send_message(chat_id, f'Количество: {number} сохранено')
        try:
            films = search_films_by_genre(genre=user_inputs[message.chat.id]['genre'], limit=number)
        except Exception as e:
            bot.send_message(chat_id, f"Ошибка при поиске: {e}")
            return

        if not films:
            bot.send_message(chat_id, "По вашему запросу ничего не найдено.")
            user_inputs.pop(chat_id, None)
            return

        genre = user_inputs[chat_id]['genre']

        # Сохраняем фильмы для пагинации
        user_films[chat_id] = films

        # Отправляем первый фильм с пагинацией
        page = 1
        keyboard = make_paginator(page, len(films))
        text = format_film_md(films[page - 1])

        bot.send_message(chat_id, text, reply_markup=keyboard, parse_mode='HTML')