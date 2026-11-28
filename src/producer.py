from kafka import KafkaProducer
import pandas as pd
import json
import random
import time

# Create a Kafka producer instance
producer = KafkaProducer(bootstrap_servers='localhost:9092')


# Define the topic
topic = 'transactions'

file = pd.read_csv('data/transaction_dataset.csv')
for i, row in file.iterrows():
    records=row.to_dict()
    producer.send(topic, value=json.dumps(records).encode('utf-8'))
    time.sleep(0.2)

# Flush and close the producer
producer.flush()
producer.close()
