import json
import random
import time
from kafka import KafkaProducer
from config import KAFKA_BOOTSTRAP_SERVERS, KAFKA_TOPIC, EVENT_INTERVAL_SECONDS
from event_generator import (
    generate_received_event,
    generate_answered_event,
    generate_finished_event,
    generate_pause_event
)

def build_producer():
    return KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        value_serializer=lambda v: json.dumps(v).encode("utf-8")
    )

def send_event(producer, event):
    producer.send(KAFKA_TOPIC, event)
    producer.flush()
    print(f"[ENVIADO] {event}")

def main():
    producer = build_producer()

    print("Iniciando simulação de call center...")
    print(f"Broker: {KAFKA_BOOTSTRAP_SERVERS}")
    print(f"Tópico: {KAFKA_TOPIC}")

    while True:
        flow_type = random.choice(["call_flow", "call_flow", "call_flow", "pause"])

        if flow_type == "pause":
            pause_event = generate_pause_event()
            send_event(producer, pause_event)
            time.sleep(EVENT_INTERVAL_SECONDS)
            continue

        received = generate_received_event()
        send_event(producer, received)
        time.sleep(1)

        answered = generate_answered_event(received)
        send_event(producer, answered)
        time.sleep(1)

        finished = generate_finished_event(answered)
        send_event(producer, finished)
        time.sleep(EVENT_INTERVAL_SECONDS)

if __name__ == "__main__":
    main()