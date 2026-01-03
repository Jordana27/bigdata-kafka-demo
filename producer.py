from kafka import KafkaProducer
import time

producer = KafkaProducer(bootstrap_servers='127.0.0.1:9092')  # IMPORTANT: 127.0.0.1

for i in range(10):
    message = f"Message {i} - Hello Kafka!"
    producer.send('test-topic', message.encode('utf-8'))
    print(f"Sent: {message}")
    time.sleep(1)

producer.flush()
