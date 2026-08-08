import requests
import pandas as pd
from pathlib import Path
import os



def extract_bitcoin_price(days: int = 30) -> pd.DataFrame:
    """
    Fetch BTC prices from CoinGecko API.

    """

    url = f"https://api.coingecko.com/api/v3/coins/bitcoin/market_chart?vs_currency=usd&days={days}"
    response = requests.get(url)
    response.raise_for_status()  # Raise an error for bad responses
    data = response.json()

    # convert list of lists to a pandas dataframe
    df = pd.DataFrame(data['prices'], columns=['timestamp', 'price'])
    return df

