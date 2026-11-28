import os

from dotenv import load_dotenv

from telegram.ext import (
    ContextTypes,
    Application,
    CommandHandler,
    MessageHandler,
    filters
)

load_dotenv()
token = os.getenv("TELEGRAM_BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("[INFO] /start is entered.")

    welcome_message = """
    👋 Welcome to Weather Information Bot!

    Hello! I'm your personal weather assistant. 🌤️

    I can help you:
    🌡️ Check the current temperature.
    💧 Find out the humidity.
    💨 Check the wind speed.
    ☀️ Get weather forecasts.

    Let's get started!

    📍 Please enter the name of a city:
    """

    await update.message.reply_text(welcome_message)


def main():
    if not token:
        raise RuntimeError("[ERROR] TELEGRAM_BOT_TOKEN is not set in .env")

    application = (Application.builder()
                  .token(token)
                  .build())

    application.add_handler(CommandHandler("start", start))

    print("[INFO] Bot is starting...")

    application.run_polling()
