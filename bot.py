import telebot
import os

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda message: True)
def auto_reply(message):
    if message.chat.type == "private":
        bot.reply_to(message, "Hello 👋 I will reply soon!")

bot.polling()
