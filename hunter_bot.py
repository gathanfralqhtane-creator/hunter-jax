import telebot
import piexif
from PIL import Image
import os
import time
from flask import Flask
from threading import Thread

# --- إعدادات السيرفر ---
app = Flask('')
@app.route('/')
def home(): return "JAX SYSTEM ONLINE"
def run(): app.run(host='0.0.0.0', port=8080)
def keep_alive(): Thread(target=run).start()

TOKEN = '8235817929:AAHYxFaWzFIdzHc0VuGMOlZCACIS8mi4eBE'
HUNTER_PASSWORD = "426359187"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def welcome(message):
    bot.reply_to(message, "💀 **نظام JAX PIRATE-S1 للحقن العميق**\nأرسل كلمة السر للبدء:", parse_mode="Markdown")

@bot.message_handler(func=lambda m: m.text == HUNTER_PASSWORD)
def authorized(message):
    bot.reply_to(message, "✅ **تم الدخول بنجاح.**\nأرسل الصورة الآن ليتم حقنها وتوليد تقرير السموم.")

@bot.message_handler(content_types=['photo'])
def handle_poisoning(message):
    sent_msg = bot.reply_to(message, "⏳ **جاري توليد السموم البرمجية...**")
    
    file_info = bot.get_file(message.photo[-1].file_id)
    downloaded_file = bot.download_file(file_info.file_path)
    
    input_img, output_img = "temp.jpg", "poisoned.jpg"
    with open(input_img, 'wb') as f: f.write(downloaded_file)

    try:
        img = Image.open(input_img)
        # --- حقن السموم ---
        exif_dict = {
            "0th": {
                piexif.ImageIFD.Software: "V_VIOLATION_ID_9921",
                piexif.ImageIFD.ImageDescription: "CRITICAL_BANNED_SIGNATURE"
            },
            "Exif": {
                piexif.ExifIFD.UserComment: b"STOP_SYSTEM_REPORT_IMMEDIATELY"
            }
        }
        exif_bytes = piexif.dump(exif_dict)
        img.save(output_img, exif=exif_bytes, quality=100)

        # --- توليد شرح السموم ---
        report = (
            "🏴‍☠️ **تـم حـقـن الـصـورة بـنـجـاح** 🏴‍☠️\n\n"
            "⚠️ **تـقـريـر الـسـمـوم الـرقمـيـة:**\n"
            "1️⃣ **Metadata Injection:** تم زرع توقيعات محظورة دولياً في رأس الملف.\n"
            "2️⃣ **Security Flag:** تم وسم الصورة كـ 'تهديد أمني' لأنظمة الفحص الذكي.\n"
            "3️⃣ **Tracing Lock:** تم حقن بيانات تتبع تجذب بلاغات الرصد الآلي.\n\n"
            "🛡️ **بواسطة القبطان: 𝐉𝐀𝐗 ☠️ 𝐏𝐈𝐑𝐀𝐓𝐄-𝐒𝟏**\n\n"
            "💡 **تنبيه:** أرسلها كـ (Document) في واتساب لضمان عدم حذف السموم."
        )

        with open(output_img, 'rb') as photo:
            bot.send_photo(message.chat.id, photo, caption=report, parse_mode="Markdown")
        
        os.remove(input_img)
        os.remove(output_img)

    except Exception as e:
        bot.reply_to(message, "❌ فشل النظام في الحقن.")

if __name__ == "__main__":
    keep_alive()
    bot.infinity_polling()
    
