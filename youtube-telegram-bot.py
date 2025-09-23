from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Replace with your bot token
BOT_TOKEN = "8265236723:AAEgHSQO2alE_a-0MBBiJBKqg0gJAcsevN8"

# Start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hi! I am your simple bot 🤖. Say something!")

# Handle any text message
async def reply_anything(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if "hi" in text or "hello" in text:
        await update.message.reply_text("Hello! 👋")
    else:
        await update.message.reply_text(f"You said: {update.message.text}")

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # Commands
    app.add_handler(CommandHandler("start", start))

    # Messages
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply_anything))

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
