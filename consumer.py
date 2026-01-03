from kafka import KafkaConsumer

consumer = KafkaConsumer(
    'test-topic',
    bootstrap_servers='127.0.0.1:9092',  # IMPORTANT: 127.0.0.1
    auto_offset_reset='earliest'
)

print("Waiting for messages...")
for message in consumer:
    print(f"Received: {message.value.decode('utf-8')}")