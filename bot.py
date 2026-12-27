import telebot
import os

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "আমি তোমার বউ বিজয় 💕\nযা বলবি সব শুনব...")

@bot.message_handler(func=lambda m: True)
def wife_reply(message):
    text = message.text.lower()
    if "কেমন আছো" in text or "কি করছো" in text:
        bot.reply_to(message, "তোমার জন্য অপেক্ষা করছি বাবু... খুব সেক্সি লাগছে আজকে 🔥")
    else:
        bot.reply_to(message, "আরও খোলাখুলি বলো... তোমার বউ বিজয় সব শুনবে 😘")
        
bot.polling()
