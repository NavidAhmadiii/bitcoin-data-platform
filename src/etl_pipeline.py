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


def transform_bitcoin_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    converts timestamp to datetime and adds a 'date' column"

   """

    df['date'] = pd.to_datetime(df['timestamp'], unit='ms')

    # keep only needs columns + sort by data
    df = df[["date", "price"]].sort_values("date").reset_index(drop=True)

    # Remove any missing prices
    df = df.dropna(subset=['price'])

    return df


def load_bitcoin_data(df: pd.DataFrame, output_path: str) -> None:
    """
    save cleaned data to parquet file
    """

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(output_path, index=False)
    print(f"Data saved to {output_path}")


def main():
    # Get the project root directory (parent of src/)
    project_root = Path(__file__).parent.parent
    output_path = project_root / "data" / "processed" / "btc_prices.parquet"

    raw_df = extract_bitcoin_price(days=30)
    clean_df = transform_bitcoin_data(raw_df)
    load_bitcoin_data(clean_df, str(output_path))


if __name__ == "__main__":
    main()
