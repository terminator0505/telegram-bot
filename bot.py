import telebot

# сюда подставлен твой токен
bot = telebot.TeleBot("8478064220:AAGQsmSC0RT461CVZ4gwgCP1QJb9M19DAss")

# Команда /start
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Я твой бот и работаю исправно ✅")
    print(f"Пользователь {message.from_user.id} ввёл команду /start")

# Текстовые сообщения (эхо)
@bot.message_handler(func=lambda message: True, content_types=['text'])
def echo_all(message):
    if not message.text.startswith("/"):  # чтобы не дублировать команды
        bot.reply_to(message, message.text)
        print(f"Получено сообщение: {message.text} от {message.from_user.id}")

# Фото
@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    bot.reply_to(message, "Классное фото 📸")
    print(f"Пользователь {message.from_user.id} отправил фото")

# Стикеры
@bot.message_handler(content_types=['sticker'])
def handle_sticker(message):
    bot.reply_to(message, "Прикольный стикер 😎")
    print(f"Пользователь {message.from_user.id} отправил стикер")

# Голосовые
@bot.message_handler(content_types=['voice'])
def handle_voice(message):
    bot.reply_to(message, "Ого, голосовое! 🎤")
    print(f"Пользователь {message.from_user.id} отправил голосовое")

bot.infinity_polling()
