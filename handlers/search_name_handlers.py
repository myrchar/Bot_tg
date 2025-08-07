from api import search_films_by_title, search_films_by_genre, format_film_md
from keyboards import make_paginator
from database import add_request, get_history
from datetime import datetime

user_inputs = {}
user_films = {}

def register_search_name_handlers(bot):
    @bot.callback_query_handler(func=lambda callback_query: callback_query.data == 'btn3')
    def handle_bat3(callback_query):
        msg = bot.send_message(callback_query.message.chat.id, "Введите название для поиска:")
        bot.register_next_step_handler(msg, process_search_name, msg.message_id)
        chat_id = callback_query.from_user.id
        date_request = datetime.now().strftime('%Y-%m-%d %H:%M:%S')  # текущая дата и время
        add_request(chat_id, '🔎по названию' ,date_request)


    def process_search_name(message, invite_message_id):
        name = message.text.strip()
        if not name:
            msg = bot.send_message(message.chat.id, "Название не может быть пустым. Попробуйте снова:")
            bot.register_next_step_handler(msg, handle_bat3, invite_message_id)
            return

        chat_id = message.chat.id
        user_inputs[chat_id] = {'name': name.lower()}
        bot.delete_message(chat_id, invite_message_id)
        bot.delete_message(chat_id, message.message_id)
        bot.send_message(chat_id, f"Ищу фильмы по названию: {name} (максимум 5 результатов)...")




        try:
            films = search_films_by_title(name=user_inputs[chat_id]['name'], limit=5)
        except Exception as e:
            bot.send_message(chat_id, f"Ошибка при поиске: {e}")
            return

        if not films:
            bot.send_message(chat_id, "По вашему запросу ничего не найдено.")
            user_inputs.pop(chat_id, None)
            return


        # Сохраняем фильмы для пагинации
        user_films[chat_id] = films

        # Отправляем первый фильм с пагинацией
        page = 1
        keyboard = make_paginator(page, len(films))
        text = format_film_md(films[page - 1])



        bot.send_message(chat_id, text, reply_markup=keyboard, parse_mode='HTML')


    @bot.callback_query_handler(func=lambda call: call.data.startswith('page:'))
    def on_page_callback(call):
        page = int(call.data.split(':')[1])
        chat_id = call.message.chat.id
        films = user_films.get(chat_id)
        if not films:
            bot.answer_callback_query(call.id, "Результаты поиска устарели, повторите запрос")
            return

        if page < 1:
            page = 1
        elif page > len(films):
            page = len(films)

        keyboard = make_paginator(page, len(films))
        text = format_film_md(films[page - 1])

        bot.edit_message_text(chat_id=chat_id, message_id=call.message.message_id,
                              text=text, reply_markup=keyboard, parse_mode='HTML')
        bot.answer_callback_query(call.id)