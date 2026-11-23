import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import yt_dlp

BOT_TOKEN = "9049798538:AAEMU5H88MVThO8N4nb2e_Nut9ryEJTKRpA"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 أهلاً بك في مريا داونلودر!\nأرسلي رابط الفيديو وسأحمله لك ✅")

async def download_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text.strip()
    if not url.startswith("http"): return
    msg = await update.message.reply_text("⏳ جاري التحميل...")
    try:
        ydl_opts = {'format': 'best', 'outtmpl': '/tmp/%(title)s.%(ext)s', 'quiet': True, 'noplaylist': True}
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            file_path = ydl.prepare_filename(info)
        await update.message.reply_video(video=open(file_path, 'rb'), caption="✅ @Maria_Downloader_bot")
        os.remove(file_path)
        await msg.delete()
    except Exception as e:
        await msg.edit_text(f"❌ فشل: {str(e)[:200]}")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download_video))
    app.run_polling()

if __name__ == "__main__":
    main()
