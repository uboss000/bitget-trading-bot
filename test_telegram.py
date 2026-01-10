import requests

print("🚀 Avvio test Telegram...")

TELEGRAM_TOKEN = "8319559708:AAHTV0gH-q0trfg4fIhC162-MdJlevkfmkA"
TELEGRAM_CHAT_ID = "420000376"

msg = "✅ Test messaggio Telegram dal bot Bitget"
url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
payload = {"chat_id": TELEGRAM_CHAT_ID, "text": msg}

try:
    r = requests.post(url, data=payload, timeout=10)
    print(f"Status code: {r.status_code}")
    print(f"Risposta: {r.text}")
except Exception as e:
    print(f"❌ Errore: {e}")
print("Bot avviato correttamente!")

