from apify_client import ApifyClient
from config import APIFY_TOKEN

client = ApifyClient(APIFY_TOKEN)

import requests

def fetch_crypto_data(asset="BTC"):
    url = f"https://api.binance.com/api/v3/klines?symbol={asset}USDT&interval=1m&limit=1000"
    
    response = requests.get(url)
    data = response.json()

    result = []
    for item in data:
        result.append({
            "timestamp": item[0],
            "price": float(item[4])
        })

    return result