import os
import threading
import time
import requests
from flask import Flask

# === MINI SERVER FLASK PER RENDER ===
app = Flask(__name__)

@app.route('/')
def home():
    return "✅ Bot attivo e funzionante su Render!"

def run_flask():
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

# Avvia Flask in un thread separato
threading.Thread(target=run_flask).start()

# === AUTO-PING OGNI 10 MINUTI ===
def keep_alive():
    hostname = os.environ.get("RENDER_EXTERNAL_HOSTNAME", "")
    if not hostname:
        return
    url = f"https://{hostname}"
    while True:
        try:
            requests.get(url, timeout=10)
            print(f"[keep_alive] Ping a {url}")
        except Exception as e:
            print(f"[keep_alive] Errore ping: {e}")
        time.sleep(600)  # ogni 10 minuti

threading.Thread(target=keep_alive).start()

# === QUI PARTE IL TUO BOT ===
def avvia_bot():
    # --- Qui metti la logica del tuo bot di trading ---
    print("✅ Bot avviato con successo!")
    # Esempio di loop continuo
    while True:
        # Qui le tue funzioni di trading o analisi
        time.sleep(5)

# Avvia il bot
if __name__ == "__main__":
    avvia_bot()
