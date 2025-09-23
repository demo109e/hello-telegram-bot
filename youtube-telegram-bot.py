from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
from googleapiclient.discovery import build
import yt_dlp
import os

BOT_TOKEN = "8265236723:AAEgHSQO2alE_a-0MBBiJBKqg0gJAcsevN8"
YOUTUBE_API_KEY = "AIzaSyC_-whq2DkWrHaXQpCrrV4zIJlOapOyTeI "

# Search YouTube
def search_youtube(query):
    youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)
    req = youtube.search().list(q=query, part="snippet", type="video", maxResults=1)
    res = req.execute()
    if not res["items"]:
        return None, None
    vid_id = res["items"][0]["id"]["videoId"]
    title = res["items"][0]["snippet"]["title"]
    return f"https://www.youtube.com/watch?v={vid_id}", title

async def start(update, context):
    await update.message.reply_text("Send me a YouTube link or search term. I’ll send you MP3 audio.")

async def handle_msg(update, context):
    text = update.message.text.strip()

    if "youtu" not in text:
        url, title = search_youtube(text)
        if not url:
            await update.message.reply_text("No results found.")
            return
        await update.message.reply_text(f"Found: {title}\n{url}")
    else:
        url = text

    await update.message.reply_text("Downloading & converting to MP3...")

    ydl_opts = {
        "format": "bestaudio",
        "outtmpl": "audio.%(ext)s",
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192"
        }]
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            file_name = ydl.prepare_filename(info).rsplit(".", 1)[0] + ".mp3"

        with open(file_name, "rb") as f:
            await update.message.reply_audio(f)

        os.remove(file_name)
    except Exception as e:
        await update.message.reply_text(f"Error: {e}")

def main():
    app = (
        ApplicationBuilder()
        .token(BOT_TOKEN)
        .connect_timeout(30)
        .read_timeout(120)
        .write_timeout(120)
        .build()
    )
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_msg))
    app.run_polling()

if __name__ == "__main__":
    main()
