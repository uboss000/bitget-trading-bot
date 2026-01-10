import os
import asyncio
from flask import Flask, request
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# ==========================
# CONFIGURAZIONE BASE
# ==========================
TOKEN = os.getenv("BOT_TOKEN")
APP_URL = "https://bitget-trading-bot-e1zk.onrender.com"

app = Flask(__name__)
application = Application.builder().token(TOKEN).build()

# ==========================
# HANDLER TELEGRAM
# ==========================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✅ Bot Bitget attivo e funzionante su Render!")

application.add_handler(CommandHandler("start", start))

# ==========================
# ROUTE FLASK
# ==========================
@app.route(f"/{TOKEN}", methods=["POST"])
def webhook():
    update = Update.de_json(request.get_json(force=True), application.bot)
    application.update_queue.put(update)
    return "ok", 200

@app.route("/")
def home():
    return "🤖 Bot Bitget attivo su Render!", 200

# ==========================
# AVVIO SERVER + WEBHOOK
# ==========================
async def set_webhook():
    webhook_url = f"{APP_URL}/{TOKEN}"
    await application.bot.set_webhook(webhook_url)
    print(f"✅ Webhook impostato su: {webhook_url}")

if __name__ == "__main__":
    print("🤖 Avvio bot Bitget...")
    asyncio.run(set_webhook())
    print("🌐 Avvio server Flask sulla porta 10000")
    app.run(host="0.0.0.0", port=10000)
