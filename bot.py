import os
import logging
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# --- Config ---
BOT_TOKEN = os.environ.get("BOT_TOKEN")  # settalo come variabile d'ambiente, mai nel codice

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Ciao! Bot online. Usa /help per i comandi disponibili."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Comandi disponibili:\n"
        "/start - avvia il bot\n"
        "/help - mostra questo messaggio\n"
        "/status - controlla se il bot è attivo"
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✅ Bot attivo e funzionante.")


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # placeholder: qui ci va la logica custom del tuo bot
    await update.message.reply_text(f"Hai scritto: {update.message.text}")


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    logger.error("Errore durante la gestione di un update:", exc_info=context.error)


def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN non impostato. Settalo come variabile d'ambiente.")

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    app.add_error_handler(error_handler)

    logger.info("Bot avviato, in ascolto...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
