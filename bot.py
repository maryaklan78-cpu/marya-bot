import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters
import yt_dlp

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def start(update, context):
    await update.message.reply_text("هلا! ارسلي رابط الفيديو")

async def download_video(update, context):
    url = update.message.text
    if not url.startswith("http"):
        return
    msg = await update.message.reply_text("جاري التحميل...")
    try:
        ydl_opts = {
            'format': 'best',
            'outtmpl': 'video.%(ext)s'
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            file_path = ydl.prepare_filename(info)
        await update.message.reply_video(video=open(file_path, 'rb'))
        os.remove(file_path)
        await msg.delete()
    except Exception as e:
        await msg.edit_text(f"فشل: {e}")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT, download_video))
    app.run_polling()

if __name__ == "__main__":
    main()
    
