import requests
import pandas as pd
from pathlib import Path
import os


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
