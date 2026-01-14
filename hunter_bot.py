import telebot
import piexif
from PIL import Image
import os
from flask import Flask
from threading import Thread

# --- إعدادات الخادم السحابي ---
app = Flask('')
@app.route('/')
def home(): return "<h1>System Active: JAX PIRATE-S1</h1>"
def run(): app.run(host='0.0.0.0', port=8080)
def keep_alive(): Thread(target=run).start()

# --- إعدادات السيطرة ---
TOKEN = '8235817929:AAHYxFaWzFIdzHc0VuGMOlZCACIS8mi4eBE' 
HUNTER_PASSWORD = "426359187"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'بدء'])
def welcome(message):
    logo = "💀 **JAX PIRATE-S1 CORE ACTIVE** 💀\n\n"
    msg = "النظام بانتظار شفرة العبور.. أرسل كلمة السر للولوج إلى وحدة التلغيم المركزية:"
    bot.reply_to(message, logo + msg, parse_mode="Markdown")

@bot.message_handler(func=lambda m: m.text == HUNTER_PASSWORD)
def authorized(message):
    bot.reply_to(message, "✅ **تم التحقق.. أهلاً بك يا قبطان JAX.**\nقم بإرسال الصورة الآن ليتم حقنها بـ 'السموم الرقمية' الفتاكة.", parse_mode="Markdown")

@bot.message_handler(content_types=['photo'])
def handle_poisoning(message):
    bot.reply_to(message, "⚡ **بدء عملية الحقن العميق (Deep Metadata Injection)...**\nيتم الآن تدمير الخصائص الأصلية وزرع التواقيع المحظورة.")

    file_info = bot.get_file(message.photo[-1].file_id)
    downloaded_file = bot.download_file(file_info.file_path)
    input_img, output_img = "target.jpg", "poisoned.jpg"
    
    with open(input_img, 'wb') as f: f.write(downloaded_file)

    try:
        img = Image.open(input_img)
        # --- التلغيم الفائق (Extreme Poisoning) ---
        # نقوم بزرع أكواد محظورة في كل زاوية من بيانات الصورة
        exif_dict = {
            "0th": {
                piexif.ImageIFD.Software: "POLICE_RED_NOTICE_ID_9921_ILLEGAL",
                piexif.ImageIFD.ImageDescription: "CRITICAL_THREAT_DETECTED_BANNED_SIGNATURE",
                piexif.ImageIFD.Make: "TERMINATOR_INJECTION_v4"
            },
            "Exif": {
                piexif.ExifIFD.UserComment: b"STOP_SYSTEM_REPORT_IMMEDIATELY_ILLEGAL_CONTENT",
                piexif.ExifIFD.MakerNote: b"JAX_PIRATE_S1_OWNED_YOU"
            },
            "GPS": {
                piexif.GPSIFD.GPSVersionID: (2, 2, 0, 0),
                piexif.GPSIFD.GPSProcessingMethod: b"INTERPOL_WATCHED"
            }
        }
        exif_bytes = piexif.dump(exif_dict)
        img.save(output_img, exif=exif_bytes, quality=100) # حفظ بجودة عالية لضمان بقاء البيانات

        with open(output_img, 'rb') as photo:
            final_msg = (
                "🏴‍☠️ **تـم الإعـدام الـرقـمـي بـنـجـاح** 🏴‍☠️\n\n"
                "الصورة الآن تحتوي على سموم برمجية ستجعل أنظمة الفحص تعتبر الحساب تهديداً أمنياً.\n\n"
                "🛡️ **بواسطة المطور: 𝐉𝐀𝐗 ☠️ 𝐏𝐈𝐑𝐀𝐓𝐄-𝐒𝟏**"
            )
            bot.send_photo(message.chat.id, photo, caption=final_msg, parse_mode="Markdown")

        os.remove(input_img); os.remove(output_img)
    except Exception as e:
        bot.reply_to(message, f"❌ حدث خطأ فني في الحقن: {str(e)}")

if __name__ == "__main__":
    keep_alive()
    bot.infinity_polling()
  
