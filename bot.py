import telebot

bot = telebot.TeleBot(
    '9223038910:AAGLhVh5RbSuCSW9jn8ZKS9FcTkpegK39_Y'
)


@bot.message_handler(commands=['start'])
def send_welcome(message):
  bot.send_message(message.chat.id, 'أهلا والله')


while True:
  try:
    bot.infinity_polling(none_stop=True)
  except Exception as e:
    time.sleep(5)

import os
import threading
from aiohttp import web

async def health_check(request):
    return web.Response(text="OK")

app = web.Application()
app.router.add_get('/', health_check)

def run_server():
    port = int(os.environ.get('PORT', 8080))
    web.run_app(app, host='0.0.0.0', port=port)

threading.Thread(target=run_server, daemon=True).start()
