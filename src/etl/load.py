import requests
import pandas as pd
from pathlib import Path
import os



producer.py

def load_bitcoin_data(df: pd.DataFrame, output_path: str) -> None:
    """
    save cleaned data to parquet file
    """

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(output_path, index=False)
    print(f"Data saved to {output_path}")
