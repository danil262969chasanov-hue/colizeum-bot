import telebot
from telebot import types
from flask import Flask, request
import os

TOKEN = "8803633423:AAGM_gTWkBFyfnQlRDirv1MiNkRweQmWDIw"
WEBAPP_URL = "https://candid-smakager-c6b3f3.netlify.app"

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot works!"

@app.route('/webhook', methods=['POST'])
def webhook():
    if request.headers.get('content-type') == 'application/json':
        json_string = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return '', 200
    return '', 403

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton("📋 Подать заявку", web_app=types.WebAppInfo(url=WEBAPP_URL))
    markup.add(btn)
    bot.send_message(message.chat.id, "Привет! Этот бот служит для помощи заполнения заявки на организацию турнира!", reply_markup=markup)

@bot.message_handler(commands=['help'])
def help_cmd(message):
    bot.send_message(message.chat.id, "Если у тебя возникают вопросы/уточнения, контакт турнирного отдела - @CSA_Tournaments")

@bot.message_handler(commands=['request'])
def request_cmd(message):
    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton("тык", web_app=types.WebAppInfo(url=WEBAPP_URL))
    markup.add(btn)
    bot.send_message(message.chat.id, 'Для заполнения заявки, нажмите сюда "тык"', reply_markup=markup)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))