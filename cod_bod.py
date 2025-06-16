import telebot
from telebot import types
from keyboards import get_inline_keyboard, get_inline_keyboard_mine , get_inline_keyboard_genres,  genres_film # импортируем функцию из другого файла
from dotenv import load_dotenv
import os
import requests
from pprint import pprint
from api import search_movies, get_movie_details

load_dotenv()
import logging
logging.basicConfig(level=logging.INFO)


API_KEY = os.getenv("API_KEY")
TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)
user_inputs = {}
# user_genres = {}
# count = 0


@bot.message_handler(commands=['start'])
def start(message):
    markup = get_inline_keyboard()  # вызываем функцию, которая возвращает клавиатуру
    bot.send_message(message.chat.id, "Выберите кнопку:", reply_markup=markup)


@bot.callback_query_handler(func=lambda callback_query: callback_query.data == "btn1")
def search_answer(callback_query):
    markup = get_inline_keyboard_mine()
    bot.edit_message_text(
        text="Вы в режиме поиск, выберете кнопку:",
        chat_id=callback_query.message.chat.id,
        message_id=callback_query.message.message_id
    )
    bot.edit_message_reply_markup(chat_id=callback_query.message.chat.id, message_id=callback_query.message.message_id, reply_markup=markup)

@bot.callback_query_handler(func=lambda callback_query: callback_query.data == "btn2")
def search_answer(callback_query):
    bot.edit_message_text(
        text="Тут будет историяа",
        chat_id=callback_query.message.chat.id,
        message_id=callback_query.message.message_id
    )


@bot.callback_query_handler(func=lambda callback_query: callback_query.data == "btn3")
def search_answer(callback_query):
    msg = bot.send_message(callback_query.message.chat.id, "Введите название для поиска:")
    bot.register_next_step_handler(msg, process_search_input, msg.message_id)


def process_search_input(message, invite_message_id):
    name = message.text.strip()
    if not name:
        msg = bot.send_message(message.chat.id, "Название не может быть пустым. Попробуйте снова:")
        bot.register_next_step_handler(msg, process_search_input, invite_message_id)
        return

        # Сохраняем название
    user_inputs[message.chat.id] = {'name': name}
    bot.delete_message(message.chat.id, invite_message_id)
    bot.delete_message(message.chat.id, message.message_id)
    bot.send_message(message.chat.id, f'Название: {name} сохранено')

    markup_2 = get_inline_keyboard_genres()
    bot.send_message(message.chat.id, "Выберите жанр фильма:", reply_markup=markup_2)


@bot.callback_query_handler(func=lambda call: call.data.startswith("genre_"))
def handle_genre_selection(call):
    genre = call.data.split("_", 1)[1]
    chat_id = call.message.chat.id
    bot.send_message(chat_id, user_inputs[chat_id]['name'])
    user_inputs[chat_id] = {'genre': genre.lower()}
    bot.delete_message(chat_id=chat_id, message_id=call.message.message_id)
    bot.answer_callback_query(call.id, text=f"Вы выбрали жанр: {genre}")
    bot.send_message(chat_id, f"Жанр '{genre.lower()}' сохранён.")
    msg = bot.send_message(call.message.chat.id, "Введите количество вариантов:")
    bot.register_next_step_handler(msg, process_search_input_2, msg.message_id, chat_id)

# def process_search_input_2(message, invite_message_id):
#     try:
#         number = int(message.text.strip())
#     except ValueError:
#         msg = bot.send_message(message.chat.id, "Это не число, давай еще раз:")
#         bot.register_next_step_handler(msg, process_search_input_2, invite_message_id)
#         return
#
#         # Сохраняем название
#     user_inputs[message.chat.id] = {'count': number}
#     bot.delete_message(message.chat.id, invite_message_id)
#     bot.delete_message(message.chat.id, message.message_id)
#     bot.send_message(message.chat.id, f'Количество: {number} сохранено')
def process_search_input_2(message, invite_message_id, chat_id):
    try:
        number = int(message.text.strip())
        if not 1 <= number <= 100:
            raise ValueError("Количество должно быть от 1 до 100")

        user_inputs[chat_id]['count'] = number


        bot.delete_message(message.chat.id, invite_message_id)
        bot.delete_message(message.chat.id, message.message_id)
        bot.send_message(chat_id, f'Количество: {number} сохранено')
        print(user_inputs[message.chat.id]['name'])
        # Запускаем поиск после получения всех параметров
        search_movies_with_params(chat_id)
    except ValueError:
        msg = bot.send_message(message.chat.id,
                               "Это не число или оно вне допустимого диапазона (1-100). Попробуйте снова:")
        bot.register_next_step_handler(msg, process_search_input_2, invite_message_id)

def search_movies_with_params(chat_id):
    if chat_id not in user_inputs:
        return False
    name = user_inputs[chat_id]['name']
    genre = user_inputs[chat_id]['genre']
    limit = user_inputs[chat_id]['count']

    # try:
    #     results = search_movies(name, limit)
    #     if results and 'Search' in results:
    #         movies = results['Search']
    #         keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    #
    #         for movie in movies:
    #             keyboard.add(movie['Title'] + ' (' + movie['Year'] + ')')
    #
    #         bot.send_message(
    #             chat_id,
    #             "Выберите фильм из списка:",
    #             reply_markup=keyboard
    #         )
    #     else:
    #         bot.send_message(chat_id, "Фильмы не найдены")
    # except Exception as e:
    #     logging.error(f"Ошибка при поиске: {e}")
    #     bot.send_message(chat_id, "Произошла ошибка при поиске")


# @bot.message_handler(func=lambda message: True)
# def handle_movie_selection(message):
#     selected_movie = message.text
#
#     # Ищем ID выбранного фильма
#     results = search_movies(selected_movie)
#     if results and 'Search' in results:
#         movie_id = results['Search'][0]['imdbID']
#         details = get_movie_details(movie_id)
#
#         if details:
#             response_text = f"Название: {details['Title']}\n"
#             response_text += f"Год: {details['Year']}\n"
#             response_text += f"Рейтинг: {details['imdbRating']}\n"
#             response_text += f"Жанр: {details['Genre']}\n"
#             response_text += f"Описание: {details['Plot']}"
#
#             bot.send_message(message.chat.id, response_text)
#         else:
#             bot.reply_to(message, "Не удалось получить детали фильма")
#     else:
#         bot.reply_to(message, "Фильм не найден")



bot.polling(none_stop=True)



