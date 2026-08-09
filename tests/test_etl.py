import pandas as pd
from src.etl.extract import extract_bitcoin_price
from src.etl.transform import transform_bitcoin_data


def test_extract_returns_correct_columns():
    # Mock the extract function to return a DataFrame with expected columns
    df = extract_bitcoin_price(days=1)

    # Assert
    assert list(df.columns) == ['timestamp', 'price']
    assert len(df) > 0  # Ensure that the DataFrame is not empty


def test_transform_create_data_columns():
    # Mock the transform function to return a DataFrame with expected transformations
    raw_df = extract_bitcoin_price(days=1)

    clean_df = transform_bitcoin_data(raw_df)

    # Assert
    assert "date" in clean_df.columns
    assert "price" in clean_df.columns
    assert pd.api.types.is_datetime64_any_dtype(
        clean_df["date"])  # Check if 'date' column is datetime


def test_transfer_remove_null_prices():
    # Mock the transform function to return a DataFrame with expected transformations
    raw_df = pd.DataFrame({
        "timestamp": [1672531200000, 1672617600000],
        "price": [10000.0, None]
    })

    clean_df = transform_bitcoin_data(raw_df)

    # Only one row should remain after removing null prices
    assert len(clean_df) == 1
    assert not clean_df["price"].isna().any()  # Ensure no null prices remain
