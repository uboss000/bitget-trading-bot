import requests
import json
import time

# === CONFIGURAZIONE TELEGRAM ===
TELEGRAM_TOKEN = "8319559708:AAHTV0gH-q0trfg4fIhC162-MdJlevkfmkA"
CHAT_ID = "420000376"

BASE_URL = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/"


def send_telegram_message(message):
    """Invia un messaggio di testo su Telegram."""
    url = BASE_URL + "sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    try:
        requests.post(url, data=payload)
    except Exception as e:
        print(f"❌ Errore nell'invio del messaggio Telegram: {e}")


def send_telegram_photo(photo_path, caption=None):
    """Invia una foto su Telegram."""
    url = BASE_URL + "sendPhoto"
    with open(photo_path, "rb") as photo:
        files = {"photo": photo}
        data = {"chat_id": CHAT_ID}
        if caption:
            data["caption"] = caption
        try:
            requests.post(url, data=data, files=files)
        except Exception as e:
            print(f"❌ Errore nell'invio della foto Telegram: {e}")


def send_telegram_file(filepath, caption=""):
    """Invia un file (es. CSV) su Telegram."""
    url = BASE_URL + "sendDocument"
    try:
        with open(filepath, "rb") as f:
            files = {"document": f}
            data = {"chat_id": CHAT_ID, "caption": caption}
            requests.post(url, data=data, files=files)
    except Exception as e:
        print(f"❌ Errore nell'invio del file Telegram: {e}")


def get_updates(offset=None):
    """Riceve aggiornamenti da Telegram."""
    url = BASE_URL + "getUpdates"
    params = {"timeout": 100, "offset": offset}
    try:
        response = requests.get(url, params=params)
        return response.json()
    except Exception as e:
        print(f"❌ Errore nel recupero aggiornamenti Telegram: {e}")
        return {}


def handle_updates(updates):
    """Gestisce i messaggi ricevuti."""
    for update in updates.get("result", []):
        message = update.get("message", {})
        text = message.get("text", "")
        if text.lower() == "/start":
            send_telegram_message("✅ Bot avviato correttamente!")
        elif text.lower() == "/stop":
            send_telegram_message("🛑 Bot fermato.")
        else:
            send_telegram_message(f"Hai scritto: {text}")


def telegram_listener():
    """Loop per ascoltare i messaggi Telegram."""
    offset = None
    while True:
        updates = get_updates(offset)
        if "result" in updates and len(updates["result"]) > 0:
            handle_updates(updates)
            offset = updates["result"][-1]["update_id"] + 1
        time.sleep(2)
