import telebot
from telebot import types
import time

# Замените 'ВАШ_API_ТОКЕН' на реальный токен от BotFather
bot = telebot.TeleBot('8735741796:AAGMHfeH3VJHIfqiLwYCtjas1Z7xZlFU7DE')

# Множество для хранения ID пользователей, прошедших капчу
passed_captcha = set()

@bot.chat_member_handler()
def new_member(message):
    # Получаем нового пользователя
    new_user = message.new_chat_members[0]
    chat_id = message.chat.id

    # Игнорируем самого бота
    if new_user.is_bot:
        return

    # Отправляем сообщение с капчей
    send_captcha(chat_id, new_user)

def send_captcha(chat_id, user):
    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton(
        text="Я не бот",
        callback_data=f"captcha_{user.id}"
    )
    markup.add(btn)

    msg = bot.send_message(
        chat_id,
        f"Добро пожаловать, {user.first_name}! Нажмите кнопку ниже, чтобы подтвердить, что вы не бот.",
        reply_markup=markup
    )

    # Запускаем таймер на 5 минут (300 секунд)
    time.sleep(300)

    # Проверяем, прошёл ли пользователь капчу
    if not has_passed_captcha(user.id):
        # Удаляем пользователя
        bot.ban_chat_member(chat_id, user.id)
        bot.send_message(chat_id, f"Пользователь {user.first_name} удалён за непрохождение капчи.")

@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    if call.data.startswith("captcha_"):
        user_id = int(call.data.split("_")[1])
        # Сохраняем факт прохождения капчи
        passed_captcha.add(user_id)
        bot.answer_callback_query(call.id, "Капча пройдена!")

def has_passed_captcha(user_id):
    return user_id in passed_captcha

if __name__ == "__main__":
    print("Бот запущен...")
    bot.polling(none_stop=True)
