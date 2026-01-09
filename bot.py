import ccxt
import pandas as pd
import time
import requests
from datetime import datetime
from config import *

# ==========================
# INIZIALIZZAZIONE
# ==========================
exchange = ccxt.bitget({
    "apiKey": API_KEY,
    "secret": API_SECRET,
    "password": PASSPHRASE,
    "enableRateLimit": True
})

# ==========================
# FUNZIONI DI SUPPORTO
# ==========================
def send_telegram_message(message):
    """Invia un messaggio su Telegram"""
    url = f"{BASE_URL}sendMessage"
    data = {"chat_id": TELEGRAM_CHAT_ID, "text": message}
    try:
        requests.post(url, data=data)
    except Exception as e:
        print("Errore Telegram:", e)

def get_signals():
    """Ottiene dati storici e calcola segnali EMA"""
    ohlcv = exchange.fetch_ohlcv(SYMBOL, timeframe=TIMEFRAME, limit=100)
    df = pd.DataFrame(ohlcv, columns=["timestamp", "open", "high", "low", "close", "volume"])
    df["EMA_SHORT"] = df["close"].ewm(span=EMA_SHORT, adjust=False).mean()
    df["EMA_LONG"] = df["close"].ewm(span=EMA_LONG, adjust=False).mean()
    last = df.iloc[-1]
    if last["EMA_SHORT"] > last["EMA_LONG"]:
        return "BUY"
    elif last["EMA_SHORT"] < last["EMA_LONG"]:
        return "SELL"
    else:
        return "HOLD"

# ==========================
# LOOP PRINCIPALE
# ==========================
send_telegram_message("✅ Bot avviato con successo e attivo su Render!")

last_ping = time.time()

while True:
    try:
        # Controllo segnale
        signal = get_signals()
        balance = exchange.fetch_balance()
        usdt_balance = balance["total"].get("USDT", 0)

        if signal == "BUY" and usdt_balance > 10:
            exchange.create_market_buy_order(SYMBOL, TRADE_AMOUNT)
            send_telegram_message(f"🟢 BUY {TRADE_AMOUNT} {SYMBOL}")
        elif signal == "SELL":
            exchange.create_market_sell_order(SYMBOL, TRADE_AMOUNT)
            send_telegram_message(f"🔴 SELL {TRADE_AMOUNT} {SYMBOL}")
        else:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] Nessuna azione. Segnale: {signal}")

        # Ping ogni 15 minuti per evitare standby su Render
        if time.time() - last_ping >= 900:  # 900 secondi = 15 minuti
            send_telegram_message("💤 Ping automatico: bot attivo e funzionante ✅")
            last_ping = time.time()

        time.sleep(3600)  # attende 1 ora prima del prossimo ciclo

    except Exception as e:
        send_telegram_message(f"⚠️ Errore: {e}")
        time.sleep(60)
