import telebot

TOKEN = "8892918337:AAG0TrcI7wC9bESP9FDihFPClx4DHOZSefA"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "👋 مرحباً بك!\n\nتم تشغيل البوت بنجاح ✅"
    )

print("Bot Started...")
bot.infinity_polling()
