import requests
import time
import traceback

# === Funzione per inviare messaggi Telegram ===
def send_telegram_message(text):
    TELEGRAM_TOKEN = "8319559708:AAHTV0gH-q0trfg4fIhC162-MdJlevkfmkA"
    TELEGRAM_CHAT_ID = "420000376"
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": text}

    try:
        r = requests.post(url, data=payload, timeout=10)
        if r.status_code != 200:
            print(f"⚠️ Errore Telegram: {r.text}")
    except Exception as e:
        print(f"❌ Errore invio Telegram: {e}")


# === Avviso all'avvio del bot ===
send_telegram_message("✅ Bot avviato con successo!")

try:
    # === Simulazione ciclo principale del bot ===
    while True:
        # Esempio: logica principale del bot di trading
        print("Esecuzione ciclo trading...")
        time.sleep(10)  # qui metti la tua logica reale

        # Esempio di notifica
        # send_telegram_message("📈 Trade eseguito con profitto +1.2%")

except KeyboardInterrupt:
    # Se l'utente ferma manualmente il bot (Ctrl + C)
    send_telegram_message("🛑 Bot arrestato manualmente.")
    print("Bot arrestato manualmente.")

except Exception as e:
    # Se il bot si blocca per un errore imprevisto
    error_trace = traceback.format_exc()
    send_telegram_message(f"❌ Errore nel bot:\n{e}\n\n{error_trace}")
    print("❌ Errore nel bot:")
    print(error_trace)

finally:
    # Messaggio finale di chiusura
    send_telegram_message("⚙️ Bot terminato.")
    print("Bot terminato.")
