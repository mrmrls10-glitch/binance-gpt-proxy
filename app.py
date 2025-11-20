from flask import Flask, jsonify
import requests
import hmac
import hashlib
import time
import os

API_KEY = os.getenv("BINANCE_API_KEY")
SECRET_KEY = os.getenv("BINANCE_SECRET_KEY")

app = Flask(__name__)

BINANCE_FAPI_URL = "https://fapi.binance.com"

@app.route("/price/<symbol>")
def price(symbol):
    r = requests.get(
        f"{BINANCE_FAPI_URL}/fapi/v1/ticker/price",
        params={"symbol": symbol.upper()}
    )
    return jsonify(r.json())

@app.route("/klines/<symbol>/<interval>")
def klines(symbol, interval):
    r = requests.get(
        f"{BINANCE_FAPI_URL}/fapi/v1/klines",
        params={"symbol": symbol.upper(), "interval": interval, "limit": 100}
    )
    return jsonify(r.json())

@app.route("/orderbook/<symbol>")
def orderbook(symbol):
    r = requests.get(
        f"{BINANCE_FAPI_URL}/fapi/v1/depth",
        params={"symbol": symbol.upper(), "limit": 50}
    )
    return jsonify(r.json())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
