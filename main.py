import os
import time
import hmac
import hashlib
import requests
import telebot
from datetime import datetime, timedelta

# === CONFIGURAZIONE ===
API_KEY = os.getenv("BITGET_API_KEY")
SECRET_KEY = os.getenv("BITGET_SECRET_KEY")
PASSPHRASE = os.getenv("BITGET_PASSPHRASE")
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

bot = telebot.TeleBot(BOT_TOKEN)
BASE_URL = "https://api.bitget.com"

# === LISTA DI COPPIE OPERATIVE ===
SYMBOLS = ["BTCUSDT_UMCBL", "ETHUSDT_UMCBL", "SOLUSDT_UMCBL"]

# === FUNZIONI BASE ===
def sign_request(method, path, query=""):
    timestamp = str(int(time.time() * 1000))
    pre_sign = timestamp + method + path + (("?" + query) if query else "")
    sign = hmac.new(SECRET_KEY.encode(), pre_sign.encode(), hashlib.sha256).hexdigest()
    return timestamp, sign

def get_usdt_to_eur():
    try:
        r = requests.get("https://api.exchangerate.host/convert?from=USDT&to=EUR")
        return r.json().get("result", 0.92)
    except:
        return 0.92

def get_positions(symbol):
    path = "/api/mix/v1/position/singlePosition"
    query = f"symbol={symbol}"
    timestamp, sign = sign_request("GET", path, query)
    headers = {
        "ACCESS-KEY": API_KEY,
        "ACCESS-SIGN": sign,
        "ACCESS-TIMESTAMP": timestamp,
        "ACCESS-PASSPHRASE": PASSPHRASE,
        "Content-Type": "application/json"
    }
    r = requests.get(BASE_URL + path + "?" + query, headers=headers)
    return r.json().get("data", None)

def get_trade_history(symbol, start_time=None, end_time=None, limit=100):
    path = "/api/mix/v1/order/history"
    query = f"symbol={symbol}&pageSize={limit}"
    if start_time and end_time:
        query += f"&startTime={start_time}&endTime={end_time}"
    timestamp, sign = sign_request("GET", path, query)
    headers = {
        "ACCESS-KEY": API_KEY,
        "ACCESS-SIGN": sign,
        "ACCESS-TIMESTAMP": timestamp,
        "ACCESS-PASSPHRASE": PASSPHRASE,
        "Content-Type": "application/json"
    }
    r = requests.get(BASE_URL + path + "?" + query, headers=headers)
    return r.json().get("data", [])

def calc_profit_in_period(symbols, days):
    total_eur = 0
    rate = get_usdt_to_eur()
    end_time = int(time.time() * 1000)
    start_time = int((datetime.utcnow() - timedelta(days=days)).timestamp() * 1000)

    for s in symbols:
        trades = get_trade_history(s, start_time, end_time)
        for t in trades:
            pnl = float(t.get("closeProfitLoss", 0))
            total_eur += pnl * rate
    return total_eur

# === COMANDI TELEGRAM ===
@bot.message_handler(commands=['profitto'])
def profitto(message):
    d = calc_profit_in_period(SYMBOLS, 1)
    w = calc_profit_in_period(SYMBOLS, 7)
    m = calc_profit_in_period(SYMBOLS, 30)
    y = calc_profit_in_period(SYMBOLS, 365)

    text = (
        "📈 *Profitto Realizzato*\n\n"
        f"🕐 Giornaliero: {d:.2f} €\n"
        f"📅 Settimanale: {w:.2f} €\n"
        f"🗓️ Mensile: {m:.2f} €\n"
        f"📆 Annuale: {y:.2f} €"
    )
    bot.reply_to(message, text)

@bot.message_handler(commands=['reports'])
def reports(message):
    rate = get_usdt_to_eur()
    text = "📊 *Report Operazioni*\n\n"

    # Operazioni aperte
    text += "🔹 *Posizioni Aperte:*\n"
    for s in SYMBOLS:
        pos = get_positions(s)
        if pos and float(pos["total"]) > 0:
            profit_usdt = float(pos["unrealizedPL"])
            margin = float(pos["margin"])
            profit_eur = profit_usdt * rate
            percent = (profit_usdt / margin) * 100 if margin > 0 else 0
            emoji = "🟢" if profit_usdt >= 0 else "🔴"
            text += f"{emoji} {s} ({pos['holdSide']}) → {profit_eur:.2f} € | {percent:.2f}%\n"
        else:
            text += f"⚪ {s}: nessuna posizione aperta\n"

    # Operazioni chiuse
    text += "\n🔸 *Ultime Operazioni Chiuse:*\n"
    for s in SYMBOLS:
        trades = get_trade_history(s, limit=5)
        if not trades:
            text += f"⚠️ {s}: nessuna operazione chiusa recente\n"
        else:
            for t in trades:
                pnl = float(t.get("closeProfitLoss", 0))
                margin = float(t.get("margin", 1))
                pnl_eur = pnl * rate
                percent = (pnl / margin) * 100 if margin > 0 else 0
                emoji = "🟢" if pnl >= 0 else "🔴"
                text += f"{emoji} {s} ({t['side']}) → {pnl_eur:.2f} € | {percent:.2f}%\n"
            text += "\n"

    bot.reply_to(message, text)

# === AVVIO ===
bot.polling(none_stop=True)
