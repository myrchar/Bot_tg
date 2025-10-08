from keyboards import get_inline_keyboard_mine, get_inline_keyboard_genres
from database import get_history, add_request

def register_callback_handlers(bot):
    @bot.callback_query_handler(func=lambda c: c.data == "btn1")
    def handle_btn1(callback_query):
        markup = get_inline_keyboard_mine()
        bot.edit_message_text("🔎Как вы хотите искать?",
                              callback_query.message.chat.id,
                              callback_query.message.message_id)
        bot.edit_message_reply_markup(callback_query.message.chat.id,
                                      callback_query.message.message_id,
                                      reply_markup=markup)

    @bot.callback_query_handler(func=lambda c: c.data == "btn2")
    def handle_btn2(callback_query):
        user_id = callback_query.from_user.id
        rows = get_history(user_id)
        if rows:
            history_text = '\n\n'.join([f"{date}: {req}" for req, date in rows])
            bot.send_message(callback_query.message.chat.id, f"Ваша история запросов:\n{history_text}")
        else:
            bot.send_message(callback_query.message.chat.id, "История запросов пуста.")


