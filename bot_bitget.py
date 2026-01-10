<<<<<<< HEAD
import requests
import matplotlib.pyplot as plt
import datetime
import os
import json
import telebot
from apscheduler.schedulers.background import BackgroundScheduler
from bitget.rest_api import bitget
from flask import Flask, request

# === CREDENZIALI BITGET ===
API_KEY = "bot_trading"
API_SECRET = "botrading2026"
PASSPHRASE = "225ad33764d1e4add8318f1bb4d3e5f9687c10ba6a7e1bdea59a3f64598b1a4c"

# === CREDENZIALI TELEGRAM ===
TELEGRAM_TOKEN = "8319559708:AAHTV0gH-q0trfg4fIhC162-MdJlevkfmkA"
TELEGRAM_CHAT_ID = "420000376"

# === FILE LOCALI ===
DATA_FILE = "equity_data.json"
GRAPH_FILE = "equity_weekly.png"

# === INIZIALIZZAZIONE ===
bot = telebot.TeleBot(TELEGRAM_TOKEN)
scheduler = BackgroundScheduler()
client = bitget(API_KEY, API_SECRET, PASSPHRASE)
app = Flask(__name__)

# === FUNZIONE PER OTTENERE TASSO USDT→EUR ===
def get_usdt_to_eur_rate():
    try:
        response = requests.get("https://api.coingecko.com/api/v3/simple/price?ids=tether&vs_currencies=eur")
        rate = response.json()["tether"]["eur"]
        return rate
    except Exception as e:
        print(f"Errore nel recupero del tasso di cambio: {e}")
        return 0.92  # fallback

# === FUNZIONE PER OTTENERE SALDO BITGET ===
def get_bitget_balance():
    try:
        response = client.account_assets('umcbl')
        for asset in response['data']:
            if asset['marginCoin'] == 'USDT':
                return float(asset['available'])
    except Exception as e:
        print(f"Errore nel recupero del saldo Bitget: {e}")
    return 0.0

# === FUNZIONE PER AGGIORNARE IL SALDO GIORNALIERO ===
def update_daily_balance():
    usdt_balance = get_bitget_balance()
    rate = get_usdt_to_eur_rate()
    eur_balance = usdt_balance * rate
    today = datetime.date.today().isoformat()

    data = {}
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            data = json.load(f)

    data[today] = eur_balance
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

    print(f"Saldo aggiornato per {today}: {eur_balance:.2f} €")

    sorted_dates = sorted(data.keys())
    if len(sorted_dates) >= 2:
        yesterday = sorted_dates[-2]
        prev_balance = data[yesterday]
        change_eur = eur_balance - prev_balance
        change_pct = (change_eur / prev_balance) * 100 if prev_balance > 0 else 0
        msg = (
            f"📊 *Report Giornaliero*\n"
            f"Data: {today}\n"
            f"Saldo: {eur_balance:.2f} €\n"
            f"Variazione: {change_eur:+.2f} € ({change_pct:+.2f}%)"
        )
    else:
        msg = f"📊 *Report Giornaliero*\nData: {today}\nSaldo iniziale: {eur_balance:.2f} €"

    bot.send_message(TELEGRAM_CHAT_ID, msg, parse_mode="Markdown")

# === CALCOLO PROFITTO CUMULATIVO ===
def calculate_cumulative_profit(data):
    dates = sorted(data.keys())
    balances = [data[d] for d in dates]
    initial_balance = balances[0]
    profit_percent = [((b - initial_balance) / initial_balance) * 100 for b in balances]
    return dates, balances, profit_percent

# === GENERAZIONE GRAFICO ===
def generate_equity_graph():
    if not os.path.exists(DATA_FILE):
        print("Nessun dato disponibile per generare il grafico.")
        return
    with open(DATA_FILE, "r") as f:
        data = json.load(f)
    if len(data) < 2:
        print("Dati insufficienti per generare il grafico.")
        return
    dates, balances, profit_percent = calculate_cumulative_profit(data)
    plt.figure(figsize=(10, 6))
    plt.plot(dates, balances, label="Saldo (€)", color="blue", linewidth=2)
    plt.plot(dates, profit_percent, label="Profitto (%)", color="green", linewidth=2)
    plt.title("Andamento Settimanale Equity (€ e %)")
    plt.xlabel("Data")
    plt.ylabel("Valore")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig(GRAPH_FILE)
    plt.close()
    print("Grafico settimanale generato.")

# === INVIO GRAFICO SU TELEGRAM ===
def send_weekly_report():
    generate_equity_graph()
    if os.path.exists(GRAPH_FILE):
        bot.send_message(TELEGRAM_CHAT_ID, "📈 *Grafico Settimanale Aggiornato!*", parse_mode="Markdown")
        with open(GRAPH_FILE, "rb") as photo:
            bot.send_photo(TELEGRAM_CHAT_ID, photo)
    else:
        bot.send_message(TELEGRAM_CHAT_ID, "⚠️ Nessun grafico disponibile da inviare.")

# === COMANDO MANUALE /grafico ===
@bot.message_handler(commands=['grafico'])
def manual_graph(message):
    send_weekly_report()

# === SCHEDULAZIONE AUTOMATICA ===
scheduler.add_job(update_daily_balance, "cron", hour=23, minute=55)
scheduler.add_job(send_weekly_report, "cron", day_of_week="sun", hour=23, minute=59)
scheduler.start()

# === WEBHOOK TELEGRAM ===
@app.route(f"/{TELEGRAM_TOKEN}", methods=["POST"])
def webhook():
    json_str = request.get_data().decode("UTF-8")
    update = telebot.types.Update.de_json(json_str)
    bot.process_new_updates([update])
    return "!", 200

@app.route("/", methods=["GET"])
def index():
    return "✅ Bot Bitget in esecuzione su Render", 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8443))
    host = "0.0.0.0"
    print(f"✅ Avvio webhook su porta {port}")
    bot.remove_webhook()
    bot.set_webhook(url=f"https://{os.environ['RENDER_EXTERNAL_HOSTNAME']}/{TELEGRAM_TOKEN}")
    app.run(host=host, port=port)
=======
import requests
import matplotlib.pyplot as plt
import datetime
import os
import json
import telebot
from apscheduler.schedulers.background import BackgroundScheduler
from bitget.rest_api import bitget
from flask import Flask, request

# === CREDENZIALI BITGET ===
API_KEY = "bot_trading"
API_SECRET = "botrading2026"
PASSPHRASE = "225ad33764d1e4add8318f1bb4d3e5f9687c10ba6a7e1bdea59a3f64598b1a4c"

# === CREDENZIALI TELEGRAM ===
TELEGRAM_TOKEN = "8319559708:AAHTV0gH-q0trfg4fIhC162-MdJlevkfmkA"
TELEGRAM_CHAT_ID = "420000376"

# === FILE LOCALI ===
DATA_FILE = "equity_data.json"
GRAPH_FILE = "equity_weekly.png"

# === INIZIALIZZAZIONE ===
bot = telebot.TeleBot(TELEGRAM_TOKEN)
scheduler = BackgroundScheduler()
client = bitget(API_KEY, API_SECRET, PASSPHRASE)
app = Flask(__name__)

# === FUNZIONE PER OTTENERE TASSO USDT→EUR ===
def get_usdt_to_eur_rate():
    try:
        response = requests.get("https://api.coingecko.com/api/v3/simple/price?ids=tether&vs_currencies=eur")
        rate = response.json()["tether"]["eur"]
        return rate
    except Exception as e:
        print(f"Errore nel recupero del tasso di cambio: {e}")
        return 0.92  # fallback

# === FUNZIONE PER OTTENERE SALDO BITGET ===
def get_bitget_balance():
    try:
        response = client.account_assets('umcbl')
        for asset in response['data']:
            if asset['marginCoin'] == 'USDT':
                return float(asset['available'])
    except Exception as e:
        print(f"Errore nel recupero del saldo Bitget: {e}")
    return 0.0

# === FUNZIONE PER AGGIORNARE IL SALDO GIORNALIERO ===
def update_daily_balance():
    usdt_balance = get_bitget_balance()
    rate = get_usdt_to_eur_rate()
    eur_balance = usdt_balance * rate
    today = datetime.date.today().isoformat()

    data = {}
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            data = json.load(f)

    data[today] = eur_balance
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

    print(f"Saldo aggiornato per {today}: {eur_balance:.2f} €")

    sorted_dates = sorted(data.keys())
    if len(sorted_dates) >= 2:
        yesterday = sorted_dates[-2]
        prev_balance = data[yesterday]
        change_eur = eur_balance - prev_balance
        change_pct = (change_eur / prev_balance) * 100 if prev_balance > 0 else 0
        msg = (
            f"📊 *Report Giornaliero*\n"
            f"Data: {today}\n"
            f"Saldo: {eur_balance:.2f} €\n"
            f"Variazione: {change_eur:+.2f} € ({change_pct:+.2f}%)"
        )
    else:
        msg = f"📊 *Report Giornaliero*\nData: {today}\nSaldo iniziale: {eur_balance:.2f} €"

    bot.send_message(TELEGRAM_CHAT_ID, msg, parse_mode="Markdown")

# === CALCOLO PROFITTO CUMULATIVO ===
def calculate_cumulative_profit(data):
    dates = sorted(data.keys())
    balances = [data[d] for d in dates]
    initial_balance = balances[0]
    profit_percent = [((b - initial_balance) / initial_balance) * 100 for b in balances]
    return dates, balances, profit_percent

# === GENERAZIONE GRAFICO ===
def generate_equity_graph():
    if not os.path.exists(DATA_FILE):
        print("Nessun dato disponibile per generare il grafico.")
        return
    with open(DATA_FILE, "r") as f:
        data = json.load(f)
    if len(data) < 2:
        print("Dati insufficienti per generare il grafico.")
        return
    dates, balances, profit_percent = calculate_cumulative_profit(data)
    plt.figure(figsize=(10, 6))
    plt.plot(dates, balances, label="Saldo (€)", color="blue", linewidth=2)
    plt.plot(dates, profit_percent, label="Profitto (%)", color="green", linewidth=2)
    plt.title("Andamento Settimanale Equity (€ e %)")
    plt.xlabel("Data")
    plt.ylabel("Valore")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig(GRAPH_FILE)
    plt.close()
    print("Grafico settimanale generato.")

# === INVIO GRAFICO SU TELEGRAM ===
def send_weekly_report():
    generate_equity_graph()
    if os.path.exists(GRAPH_FILE):
        bot.send_message(TELEGRAM_CHAT_ID, "📈 *Grafico Settimanale Aggiornato!*", parse_mode="Markdown")
        with open(GRAPH_FILE, "rb") as photo:
            bot.send_photo(TELEGRAM_CHAT_ID, photo)
    else:
        bot.send_message(TELEGRAM_CHAT_ID, "⚠️ Nessun grafico disponibile da inviare.")

# === COMANDO MANUALE /grafico ===
@bot.message_handler(commands=['grafico'])
def manual_graph(message):
    send_weekly_report()

# === SCHEDULAZIONE AUTOMATICA ===
scheduler.add_job(update_daily_balance, "cron", hour=23, minute=55)
scheduler.add_job(send_weekly_report, "cron", day_of_week="sun", hour=23, minute=59)
scheduler.start()

# === WEBHOOK TELEGRAM ===
@app.route(f"/{TELEGRAM_TOKEN}", methods=["POST"])
def webhook():
    json_str = request.get_data().decode("UTF-8")
    update = telebot.types.Update.de_json(json_str)
    bot.process_new_updates([update])
    return "!", 200

@app.route("/", methods=["GET"])
def index():
    return "✅ Bot Bitget in esecuzione su Render", 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8443))
    host = "0.0.0.0"
    print(f"✅ Avvio webhook su porta {port}")
    bot.remove_webhook()
    bot.set_webhook(url=f"https://{os.environ['RENDER_EXTERNAL_HOSTNAME']}/{TELEGRAM_TOKEN}")
    app.run(host=host, port=port)
>>>>>>> dff5ed7 (Fix build.sh line endings)
