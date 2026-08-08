from sqlalchemy import create_engine
from pathlib import Path
from ast import Load
import pandas as pd
import requests
import os


def load_bitcoin_data(df: pd.DataFrame, output_path: str) -> None:
    """
    save cleaned data to parquet file
    """

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(output_path, index=False)
    print(f"Data saved to {output_path}")


def load_to_postgres(df: pd.DataFrame, table_name: str = "btc_price") -> None:
    """
    Load DataFrame to PostgreSQL table.
    Uses connection info from environment variables.

    """
    host = os.getenv("POSTGRES_HOST", 'localhost')
    port = os.getenv("POSTGRES_PORT", '5432')
    db = os.getenv("POSTGRES_DB", 'postgres')
    user = os.getenv("POSTGRES_USER", 'postgres')
    password = os.getenv("POSTGRES_PASSWORD", 'postgres')

    engine = create_engine(
        f"postgresql://{user}:{password}@{host}:{port}/{db}")
    df.to_sql(table_name, engine, if_exists="replace", index=False)
    print(f"Loaded {len(df)} rows to PostgreSQL table: {table_name}")
