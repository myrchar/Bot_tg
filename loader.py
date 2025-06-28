import telebot
from telebot import types
from keyboards import (get_inline_keyboard, get_inline_keyboard_mine , get_inline_keyboard_genres, genres_film, make_paginator) # импортируем функцию из другого файла
from dotenv import load_dotenv
import os
import requests
from pprint import pprint
from api import search_films_by_genre, search_films_by_title, format_film_md
from database import init_db, add_search_history, get_user_history


load_dotenv()
import logging
logging.basicConfig(level=logging.INFO)


API_KEY = os.getenv("API_KEY")
TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)
user_inputs = {}
# user_genres = {}
# count = 0
user_films = {}
init_db()


@bot.message_handler(commands=['start'])
def start(message):
    markup = get_inline_keyboard()  # вызываем функцию, которая возвращает клавиатуру
    bot.send_message(message.chat.id, "Выберите кнопку:", reply_markup=markup)


@bot.callback_query_handler(func=lambda callback_query: callback_query.data == "btn1")
def search_answer(callback_query):
    markup = get_inline_keyboard_mine()
    bot.edit_message_text(
        text="🔎Как вы хотите искать?",
        chat_id=callback_query.message.chat.id,
        message_id=callback_query.message.message_id
    )
    bot.edit_message_reply_markup(chat_id=callback_query.message.chat.id, message_id=callback_query.message.message_id, reply_markup=markup)

@bot.callback_query_handler(func=lambda callback_query: callback_query.data == "btn2")
def search_answer2(callback_query):
    chat_id = callback_query.message.chat.id
    history = get_user_history(chat_id, limit=3)
    if not history:
        bot.send_message(chat_id, "История поиска пуста.")
        return

    for record in history:
        text = (f"🕒 <b>Дата:</b> {record['timestamp']}\n"
                f"🔍 <b>Запрос:</b> {record['query']}\n"
                f"🎯 <b>Жанр:</b> {record['genre']}\n"
                f"📊 <b>Найдено фильмов:</b> {record['count']}\n\n")

        media_group = []
        for movie_text in record['result_text']:
            bot.send_message(chat_id, movie_text)

        bot.send_message(chat_id, text, parse_mode='HTML')
        if media_group:
            bot.send_media_group(chat_id, media_group)


@bot.callback_query_handler(func=lambda callback_query: callback_query.data == 'btn3')
def handle_bat3(callback_query):
    msg = bot.send_message(callback_query.message.chat.id, "Введите название для поиска:")
    bot.register_next_step_handler(msg, process_search_name, msg.message_id)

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

    add_search_history(chat_id, user_inputs[chat_id]['name'], len(films), genre=None, result_text=text)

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




@bot.callback_query_handler(func=lambda callback_query: callback_query.data == 'btn4')
def handle_bat4(callback_query):
    markup_2 = get_inline_keyboard_genres()
    bot.send_message(callback_query.message.chat.id, "Выберите жанр фильма:", reply_markup=markup_2)


@bot.callback_query_handler(func=lambda call: call.data.startswith("genre_"))
def handle_genre_selection(call):
    genre = call.data.split("_", 1)[1]
    chat_id = call.message.chat.id

    user_inputs[chat_id] = {'genre': genre.lower()}
    bot.delete_message(chat_id=chat_id, message_id=call.message.message_id)
    bot.answer_callback_query(call.id, text=f"Вы выбрали жанр: {genre}")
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

    add_search_history(chat_id, query=None, count=number, genre=str(genre), result_text=text)

    bot.send_message(chat_id, text, reply_markup=keyboard, parse_mode='HTML')






