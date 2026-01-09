# ==========================
# CONFIGURAZIONE BOT TRADING
# ==========================

# ? CREDENZIALI API BITGET
API_KEY = "bot_trading"
API_SECRET = "botrading2026"
PASSPHRASE = "225ad33764d1e4add8318f1bb4d3e5f9687c10ba6a7e1bdea59a3f64598b1a4c"

# ? CREDENZIALI TELEGRAM
TELEGRAM_TOKEN = "8319559708:AAHTV0gH-q0trfg4fIhC162-MdJlevkfmkA"
TELEGRAM_CHAT_ID = "420000376"

# ⚙️ PARAMETRI DI TRADING
SYMBOL = "BTC/USDT"       # Coppia da tradare
TIMEFRAME = "1h"          # Intervallo temporale (es. 1m, 5m, 15m, 1h, 4h)
EMA_SHORT = 9             # EMA veloce
EMA_LONG = 21             # EMA lenta
TRADE_AMOUNT = 0.0006     # Quantità da tradare (in BTC nel caso di BTC/USDT)

# ? URL BASE TELEGRAM (costruito automaticamente)
BASE_URL = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/"
