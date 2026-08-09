from src.etl.extract import extract_bitcoin_price
from kafka import KafkaProducer
import json
import time


def send_bitcoin_data_to_kafka(topic: str = 'bitcoin-prices'):
    producer = KafkaProducer(
        bootstrap_servers='localhost:9092',
        value_serializer=lambda v: json.dumps(v).encode('utf-8')
    )

    def extract_bitcoin_price(days=1):
        for _, row in df.iterrows():
            message = {
                'timestamp': row['timestamp'],
                'price': row['price']
            }
            producer.send(topic, value=message)
            print(f"sent:{message}")
            time.sleep(1)  # Sleep for 1 second to simulate real-time streaming
    producer.flush()
    producer.close()
