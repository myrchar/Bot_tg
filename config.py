from dotenv import load_dotenv
import os
import telebot

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)
API_KEY = os.getenv("API_KEY")
BASE_URL = 'https://api.kinopoisk.dev/v1.4/movie'