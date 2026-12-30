import telebot
bot = telebot.TeleBot('9223038910:AAGLhVh5RbSuCSW9jn8ZKS9FcTkpegK39_Y')
@bot.message_handler(commands=['start'])
def send_welcome(message):
        bot.send_message(
            message.chat.id, 'هلا والله!'
        )
  
bot.infinity_polling()
