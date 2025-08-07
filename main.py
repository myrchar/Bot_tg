from config import bot
import telebot
import os
from handlers import (register_start_handler,
                      register_callback_handlers,
                      register_search_name_handlers,
                      register_search_genre_handlers)



register_start_handler(bot)
register_callback_handlers(bot)
register_search_name_handlers(bot)
register_search_genre_handlers(bot)

if __name__ == "__main__":
    bot.polling()