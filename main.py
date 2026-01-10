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

def run_web():
    """
    Avvia il server Flask sulla porta richiesta da Render.
    """
    port = int(os.environ.get("PORT", 10000))  # default 10000 se PORT non esiste
    print(f"🌐 Avvio server Flask sulla porta {port}")
    app.run(host="0.0.0.0", port=port, debug=False, use_reloader=False)


# ==============================
# LOGICA DEL BOT
# ==============================
def start_bot():
    print("🤖 Avvio bot Bitget...")
    while True:
        # Qui metti la tua logica di trading
        print("Esecuzione strategia trading...")
        time.sleep(30)


# ==============================
# KEEP ALIVE (PING AUTOMATICO)
# ==============================
def keep_alive():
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
        time.sleep(600)


# ==============================
# AVVIO COMPLETO
# ==============================
if __name__ == "__main__":
    # Avvia Flask nel thread principale (necessario per Render)
    threading.Thread(target=start_bot, daemon=True).start()
    threading.Thread(target=keep_alive, daemon=True).start()
    run_web()
