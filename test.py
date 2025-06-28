import os
import requests
from pprint import pprint
from dotenv import load_dotenv

load_dotenv()
import logging
logging.basicConfig(level=logging.INFO)


API_KEY = os.getenv("API_KEY")
TOKEN = os.getenv("BOT_TOKEN")

# Создаем словарь с отступами для лучшей читаемости
film_info = {
    "id": 8261889,
    "name": "Вальс со смертью",
    "alternativeName": None,
    "enName": None,
    "type": "movie",
    "typeNumber": 1,
    "year": 2025,
    "description": "О балерине, которая стала узницей немецкого концлагеря.",
    "shortDescription": None,
    "status": None,
    "rating": {
        "kp": 0,
        "imdb": 0,
        "filmCritics": 0,
        "russianFilmCritics": 0,
        "await": 0
    },
    "votes": {
        "kp": 0,
        "imdb": 0,
        "filmCritics": 0,
        "russianFilmCritics": 0,
        "await": 0
    },
    "movieLength": None,
    "totalSeriesLength": None,
    "seriesLength": None,
    "ratingMpaa": None,
    "ageRating": 16,
    "genres": [
        {"name": "драма"},
        {"name": "военный"}
    ],
    "countries": [
        {"name": "Россия"}
    ],
    "top10": None,
    "top250": None,
    "isSeries": False,
    "ticketsOnSale": False
}

import telebot
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup


bot = telebot.TeleBot(TOKEN)

TOTAL_PAGES = 30

# Пример содержимого страниц
pages = [f"Содержимое страницы {i}" for i in range(1, TOTAL_PAGES + 1)]


def make_paginator(current_page, total_pages):
    buttons = []

    # Кнопка 1 всегда
    buttons.append(InlineKeyboardButton('1', callback_data='page:1'))

    # "..." если нужно
    if current_page > 4:
        buttons.append(InlineKeyboardButton('...', callback_data='ignore'))

    # 2 страницы слева от текущей
    start = max(2, current_page - 2)
    for i in range(start, current_page):
        buttons.append(InlineKeyboardButton(str(i), callback_data=f'page:{i}'))

    # Текущая страница (выделена, без callback)
    buttons.append(InlineKeyboardButton(f'[{current_page}]', callback_data='ignore'))

    # 2 страницы справа от текущей
    end = min(current_page + 3, total_pages)
    for i in range(current_page + 1, end):
        buttons.append(InlineKeyboardButton(str(i), callback_data=f'page:{i}'))

    # "..." если нужно
    if current_page < total_pages - 3:
        buttons.append(InlineKeyboardButton('...', callback_data='ignore'))

    # Кнопка последней страницы (если больше 1)
    if total_pages > 1:
        buttons.append(InlineKeyboardButton(str(total_pages), callback_data=f'page:{total_pages}'))

    keyboard = InlineKeyboardMarkup(row_width=7)
    keyboard.add(*buttons)

    # Навигационные кнопки снизу
    nav_buttons = [
        InlineKeyboardButton('⏮️', callback_data='page:1'),
        InlineKeyboardButton('⬅️', callback_data=f'page:{max(current_page - 1, 1)}'),
        InlineKeyboardButton('➡️', callback_data=f'page:{min(current_page + 1, total_pages)}'),
        InlineKeyboardButton('⏭️', callback_data=f'page:{total_pages}')
    ]
    keyboard.row(*nav_buttons)

    return keyboard


@bot.message_handler(commands=['start'])
def start(message):
    current_page = 1
    keyboard = make_paginator(current_page, TOTAL_PAGES)
    bot.send_message(message.chat.id, pages[current_page - 1], reply_markup=keyboard)


@bot.callback_query_handler(func=lambda call: call.data.startswith('page:'))
def on_page_callback(call):
    page = int(call.data.split(':')[1])
    if page < 1:
        page = 1
    elif page > TOTAL_PAGES:
        page = TOTAL_PAGES

    keyboard = make_paginator(page, TOTAL_PAGES)
    bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        text=pages[page - 1],
        reply_markup=keyboard
    )
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda call: call.data == 'ignore')
def ignore_callback(call):
    # Просто подтверждаем, чтобы не висело "часики"
    bot.answer_callback_query(call.id)


bot.infinity_polling()
