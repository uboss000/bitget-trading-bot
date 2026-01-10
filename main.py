import os
import time
import threading
import requests
from flask import Flask

# ==============================
# SERVER WEB PER RENDER
# ==============================
app = Flask(__name__)

@app.route('/')
def home():
    return "✅ Bot Bitget attivo e funzionante!"

@app.route('/ping')
def ping():
    return "pong", 200


def run_web():
    """
    Avvia un piccolo server Flask per Render.
    Render richiede che il servizio apra una porta per considerarlo 'Live'.
    """
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)


# ==============================
# FUNZIONE KEEP ALIVE (ANTI-SLEEP)
# ==============================
def keep_alive():
    """
    Mantiene attivo il servizio Render anche nel piano gratuito,
    inviando un ping periodico all’URL pubblico.
    """
    url = os.getenv("RENDER_EXTERNAL_URL")
    if not url:
        print("⚠️ Nessun URL Render trovato, skip ping.")
        return

    while True:
        try:
            requests.get(url)
            print(f"✅ Ping inviato a {url}")
        except Exception as e:
            print(f"❌ Ping fallito: {e}")
        time.sleep(600)  # ogni 10 minuti


# ==============================
# LOGICA DEL BOT
# ==============================
def start_bot():
    print("🤖 Bot Bitget avviato...")
    while True:
        # Qui metti la tua logica di trading
        print("Esecuzione strategia trading...")
        time.sleep(30)


# ==============================
# AVVIO THREAD WEB + BOT
# ==============================
if __name__ == "__main__":
    # Avvia il server web (necessario per Render)
    threading.Thread(target=run_web, daemon=True).start()

    # Avvia il keep-alive (ping periodico)
    threading.Thread(target=keep_alive, daemon=True).start()

    # Avvia il bot principale
    start_bot()
