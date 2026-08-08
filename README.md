# Bitcoin Price ETL Pipeline

Fetches last 30 days of BTC/USD prices from CoinGecko API,  
cleans timestamps, and saves as Parquet.

## How to run

```bash
pip install -r requirements.txt
python src/etl_pipeline.py
```
