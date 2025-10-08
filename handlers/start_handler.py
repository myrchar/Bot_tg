from keyboards import get_inline_keyboard

def register_start_handler(bot):
    @bot.message_handler(commands=['start'])
    def start(message):
        markup = get_inline_keyboard()
        bot.send_message(message.chat.id, "Выберите кнопку:", reply_markup=markup)
