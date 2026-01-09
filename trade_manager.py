import ccxt
from config import API_KEY, API_SECRET, PASSPHRASE, SYMBOL, TRADE_AMOUNT

exchange = ccxt.bitget({
    'apiKey': API_KEY,
    'secret': API_SECRET,
    'password': PASSPHRASE
})

def place_order(side):
    order = exchange.create_market_order(SYMBOL, side, TRADE_AMOUNT)
    return order
