# === main.py ===
from flask import Flask
import threading
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# ==============================
# 🔧 CONFIGURAZIONE
# ==============================
TOKEN = "8319559708:AAHTV0gH-q0trfg4fIhC162-MdJlevkfmkA"  # <-- inserisci qui il tuo token Telegram
PORT = 10000  # Porta usata da Render per Flask

# ==============================
# 🌐 FLASK SERVER (keep-alive)
# ==============================
app_flask = Flask(__name__)

@app_flask.route('/')
def home():
    return "✅ Bot attivo e funzionante su Render!"

def run_flask():
    app_flask.run(host="0.0.0.0", port=PORT)

# ==============================
# 🤖 TELEGRAM BOT
# ==============================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Ciao! 🤖 Il bot è online e pronto all’uso ✅")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Ecco i comandi disponibili:\n/start - Avvia il bot\n/help - Mostra questo messaggio")

def run_bot():
    application = ApplicationBuilder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.run_polling()

# ==============================
# 🚀 AVVIO
# ==============================
if __name__ == "__main__":
    threading.Thread(target=run_flask).start()  # Avvia Flask in background
    run_bot()  # Avvia il bot Telegram in polling
