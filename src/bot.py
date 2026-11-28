import os

from dotenv import load_dotenv

from telegram import Update

from telegram.ext import (
    ContextTypes,
    Application,
    CommandHandler,
    MessageHandler,
    filters
)

from geo_info import get_city_info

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

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message.text
    print(f"[INFO] Recived message: {message}")
    
    city_info = get_city_info(message)
    print(f"[INFO] City info: {city_info}")



def main():
    if not token:
        raise RuntimeError("[ERROR] TELEGRAM_BOT_TOKEN is not set in .env")

    application = (Application.builder()
                  .token(token)
                  .build())

    print("[INFO] Bot is starting...")

    application.add_handler(CommandHandler("start", start))

    application.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND, handle_message))
    application.run_polling()


if __name__ == "__main__":
    main()
