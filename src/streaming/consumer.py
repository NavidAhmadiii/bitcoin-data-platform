from src.etl.transform import transform_bitcoin_data
from src.etl.load import load_bitcoin_data
from kafka import KafkaConsumer
import pandas as pd
import json
import time


def consume_and_process(topic: str = "bitcoin-prices"):
    consumer = KafkaConsumer(
        topic,
        bootstrap_servers='localhost:9092',
        value_deserializer=lambda m: json.loads(m.decode('utf-8'))
    )

    messages = []
    for i, message in enumerate(consumer):
        messages.append(message.value)
        if i >= 10:
            break

    df = pd.DataFrame(messages)
    clean_df = transform_bitcoin_data(df)
    load_bitcoin_data(clean_df, "data/processed/streaming_btc.parquet")
