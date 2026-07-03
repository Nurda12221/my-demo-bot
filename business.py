import telebot
from telebot import types

TOKEN = "8941057207:AAHzb2QtjibhKV1rT6fdEykzy5D6WULMNS4" 
bot = telebot.TeleBot(TOKEN)

# Главное меню с кнопками
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("📋 Каталог товаров / Меню")
    btn2 = types.KeyboardButton("📍 Адрес и контакты")
    btn3 = types.KeyboardButton("⏱️ Режим работы")
    btn4 = types.KeyboardButton("📞 Связаться с менеджером")
    markup.add(btn1, btn2)
    markup.add(btn3, btn4)
    return markup

@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_name = message.from_user.first_name
    bot.send_message(
        message.chat.id, 
        f"Салам, {user_name}! Добро пожаловать в наш бот-помощник. Выберите нужный раздел в меню ниже 👇", 
        reply_markup=main_menu()
    )

@bot.message_handler(content_types=['text'])
def handle_text(message):
    text = message.text

    if text == "📋 Каталог товаров / Меню":
        bot.send_message(message.chat.id, "📦 Наш каталог:\n1. Товар №1 — 5000 тг\n2. Товар №2 — 7500 тг\n3. Товар №3 — 12000 тг\n\nДля заказа напишите менеджеру!")
        
    elif text == "📍 Адрес и контакты":
        bot.send_message(message.chat.id, "📍 Мы находимся в г. Актобе, ул. [Название улицы], ТРЦ [Название].\n📞 Телефон: +7 (707) XXX-XX-XX")
        
    elif text == "⏱️ Режим работы":
        bot.send_message(message.chat.id, "🕒 Каждый день без выходных: с 10:00 до 22:00.")
        
    elif text == "📞 Связаться с менеджером":
        # Тут будет ссылка на аккаунт владельца бизнеса
        bot.send_message(message.chat.id, "По всем вопросам и для оформления заказа пишите сюда: @твой_телеграм")
        
    else:
        bot.send_message(message.chat.id, "Пожалуйста, используйте кнопки в меню 👇", reply_markup=main_menu())

print("Бизнес-шаблон запущен...")
bot.infinity_polling()
