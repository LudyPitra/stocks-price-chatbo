import os
import requests
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("STOCK_API_KEY")

def stock_price_consult(symbol):
    url = f"https://finnhub.io/api/v1/quote?symbol={symbol}&token={token}"
    
    response = requests.get(url=url)

    try:
        response.raise_for_status()
    except requests.HTTPError as error:
        print(f"HTTP error occurred: {error}")
        result = None
    else:
        result = response.json()
        return result