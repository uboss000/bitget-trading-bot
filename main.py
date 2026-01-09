import os
import pandas as pd
import time
from datetime import datetime, timedelta
from telegram_utils import send_telegram_message, send_telegram_file

# Variabile per tenere traccia dell'ultimo report inviato
last_report_date = None


def log_trade(action, price, size, profit):
    """Salva ogni operazione nel file CSV giornaliero."""
    today = datetime.now().strftime("%Y-%m-%d")
    filename = f"trades_{today}.csv"

    # Crea il file se non esiste
    file_exists = os.path.exists(filename)
    df = pd.DataFrame([{
        "datetime": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "action": action,
        "price": price,
        "size": size,
        "profit": profit
    }])

    df.to_csv(filename, mode='a', index=False, header=not file_exists)


def send_daily_report():
    """Invia su Telegram il riepilogo giornaliero e il file CSV."""
    today = datetime.now().strftime("%Y-%m-%d")
    filename = f"trades_{today}.csv"

    if not os.path.exists(filename):
        return

    df = pd.read_csv(filename)
    if df.empty:
        return

    summary = f"📊 *Riepilogo Operazioni del {today} (00:00 - 23:59)*\n\n"
    for _, row in df.iterrows():
        summary += f"🕒 {row['datetime']} | {row['action'].upper()} | Prezzo: {row['price']:.2f} | Size: {row['size']} | Profitto: {row['profit']}\n"

    send_telegram_message(summary)
    send_telegram_file(filename, f"📁 File CSV delle operazioni del {today}")


def main_loop():
    """Loop principale del bot."""
    global last_report_date
    last_report_date = datetime.now().date()

    while True:
        now = datetime.now()

        # Esempio di log automatico (puoi sostituirlo con la tua logica di trading)
        # log_trade("buy", 123.45, 1.0, 0.0)

        # Alle 23:59 invia il report giornaliero
        if now.hour == 23 and now.minute == 59 and (last_report_date != now.date()):
            send_daily_report()
            last_report_date = now.date()

        time.sleep(30)  # Controlla ogni 30 secondi


if __name__ == "__main__":
    main_loop()
