import telebot
import random
import time
from datetime import datetime
import os
from test import get_duck_image_url
from telebot import types

image = os.listdir("image")

def board():
    buttons = types.InlineKeyboardMarkup()
    left_button = types.InlineKeyboardButton("<<" , callback_data="left")
    right_button = types.InlineKeyboardButton(">>" , callback_data="right")
    exit_button = types.InlineKeyboardButton("BACK" , callback_data="exit")
    middle_button = types.InlineKeyboardButton(f"1/{len(image) // 2}" , callback_data="middle")
    buttons.add(left_button , right_button , middle_button)
    buttons.add(exit_button)
    return buttons






# Замени 'YOUR_TOKEN_HERE' на токен
TOKEN = '8126310581:AAH9CpF_CxofJr5t_0bB6dDFyJB9MsPr5qc'
bot = telebot.TeleBot(TOKEN)

# 1. Хендлер для команды /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я бот с 10 функциями. Напиши /help, чтобы узнать, что я умею.")

# 2. Хендлер для команды /help
@bot.message_handler(commands=['help'])
def send_help(message):
    help_text = """
    Я умею:
    /hello - Приветствие
    /fortune - Предсказание дня
    /date = Текущая дата
    /dice - Бросить игральный кубик
    /coin - Бросить монетку (орел/решка)
    /time - Текущее время
    /random - Случайное число от 1 до 100
    /photo - Случайное фото
    /echo - Повторю твое сообщение
    /info - Информация о тебе
    /reverse - Переворачивает текст
    /ptichka - кидает птичку
    """
    bot.reply_to(message, help_text)

@bot.message_handler(commands='hello')
def send_hello(message):
    bot.reply_to(message, "Привет!")

@bot.message_handler(commands=['fortune'])
def send_fortune(message):
    
    fortunes = [
    "Тебя ждёт неудача",
    "Тебя ждёт удача!!",
    "ты не воч демо",
    "ты воч демо",
    "у тебя будет хороший день ",
    "у тебя будет плохо день",
    "у тебя будет всё как обычно"
    ]

    random_fortune = random.choice(fortunes)
    bot.reply_to(message, {random_fortune} )

@bot.message_handler(commands=['info'])
def get_user_info(message):
    user_id = message.from_user.id
    first_name = message.from_user.first_name
    with open('images/cat.jpg', 'rb') as f:
        bot.send_photo(message.chat.id, f)

@bot.message_handler(commands=['time'])
def ger_time(message):
    current_time = datetime.now().strftime("%H:%M:%S")
    bot.reply_to(message, f"Текущее время: {current_time}")


@bot.message_handler(commands=['date'])
def get_date(message):
    today = datetime.now().strftime("%d.%m.%Y")
    bot.reply_to(message, f"Сегодняшняя дата: {today}")



@bot.message_handler(commands=['ptichka'])
def get_meme(message):
    with open('D:\my_python\l5\image/Vr',  'rb') as f:
        bot.send_photo(message.chat.id, f)

@bot.message_handler(commands=['duck'])
def duck(message):
    image_url = get_duck_image_url()
    bot.reply_to(message, image_url)

# 14 Хендлер, который отвечает на любое текстовое сообщение (Эхо)
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)
print("Бот запущен. Напиши /help, чтобы начать.")
bot.polling(none_stop=True)



















