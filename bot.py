import telebot
from telebot import TeleBot
from config import TOKEN
from main import Car
from main import car1, car2, car3, car4, car5, car6, car7, car8, car9, car10
from random import choice
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """\
Привет, я чат бот который повторяет за тобой.
/info - Узнать команды\
""")

@bot.message_handler(commands=['info'])
def info(message):
    bot.reply_to(message, """\
Я бот который просто повторяет за тобой
у меня есть такие команды как:
/car - создание автомобиля\n
/coin - монетка\
""")

@bot.message_handler(commands=['coin'])
def coin_handler(message):
    coin = choice(["ОРЕЛ", "РЕШКА"])
    bot.reply_to(message, coin)

@bot.message_handler(commands=['car'])
def create_car(message):
    car = Car()
    bot.reply_to(message, "Вы создали автомобиль:" + choice([car.info(), car1.info(), car2.info(), car3.info(), car4.info(), car5.info(), car6.info(), car7.info(), car8.info(), car9.info(), car10.info()]))

@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)

bot.infinity_polling()