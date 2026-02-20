import telebot
import requests
import os
import sys

token = os.getenv("TELEGRAM_TOKEN")
Binance_URL = "https://api.binance.com/api/v3/ticker/price"

if not token:
    print("token environment variable not set.")
    sys.exit(1)

crypto = telebot.TeleBot(token)

@crypto.message_handler(commands = ['start','help'])
def send_respond(message):
    crypto.reply_to(message, ".\n🎊Welcome to 'CryptoSnitch'🎊\n\nEnter the currency symbol, to see\nit's price, at the moment.\n\nExample: btc")


@crypto.message_handler(func= lambda m: True)
def show_price(message):
    # symbol = message.text.upper()
    # response = requests.get(f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}")
    # data = response.json()
    # if response.status_code == 200:
    #     crypto.reply_to(message,f"{data['symbol']}, price is: {data['price']}")
    # else:
    #     crypto.reply_to(message, "Invalid currency name!")
    symbol = message.text.upper().strip()
    if not symbol.endswith("USDT"):
        symbol+="USDT"
    try:
        response = requests.get(Binance_URL, params = {"symbol":symbol}, timeout =5)
        response.raise_for_status()
        data = response.json()
        price = float(data['price'])
        crypto.reply_to(message, f"'{data['symbol']}' price is $ {price:,.2f}")
    except requests.exceptions.HTTPError:
        crypto.reply_to(message, "Invalid Currency Symbol!")
    except requests.exceptions.RequestException:
        crypto.reply_to(message, "Network Error, Try again later")


if __name__ == "__main__":
    crypto.infinity_polling()

