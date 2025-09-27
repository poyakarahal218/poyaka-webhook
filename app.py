from flask import Flask, request
from telegram import Bot
import logging

# معلوماتك الخاصة
TELEGRAM_TOKEN = "8316586435:AAHf0ccCdgTh43jvGicUm56cJvUtn_geojw"
CHAT_ID = 6473729877  # ← رقم بدون علامات اقتباس

# إعداد البوت
bot = Bot(token=TELEGRAM_TOKEN)
app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

@app.route('/webhook', methods=['POST'])
def webhook():
    update = request.json
    logging.info(update)

    # إرسال الرسالة إلى Telegram
    bot.send_message(chat_id=CHAT_ID, text=str(update))

    return "OK"
