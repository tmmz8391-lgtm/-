import telebot

bot = telebot.TeleBot(
    '9223038910:AAGLhVh5RbSUcSW9Jn8ZK59FcTkpegK39_Y'
)


@bot.message_handler(commands=['start'])
def send_welcome(message):
  bot.send_message(message.chat.id, 'أهلا والله')


while True:
  try:
    bot.infinity_polling(none_stop=True)
  except Exception as e:
    time.sleep(5)
          
