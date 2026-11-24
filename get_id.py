
import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
)

load_dotenv()

async def identify(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if update.effective_chat.type != "private":
        return
    print(f"Telegram user ID: {user.id}")
    await update.message.reply_text(
        f"Your Telegram user ID is: {user.id}"
    )

app = ApplicationBuilder().token(
    os.environ["TELEGRAM_BOT_TOKEN"]
).build()

app.add_handler(CommandHandler("id", identify))

print("Send /id to your bot in a private chat.")
app.run_polling()
