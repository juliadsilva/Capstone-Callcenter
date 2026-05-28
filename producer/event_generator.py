import random
from datetime import datetime, timedelta
from faker import Faker

fake = Faker("pt_BR")

QUEUES = ["vendas", "suporte", "financeiro", "cancelamento"]
AGENTS = [f"A{i:02d}" for i in range(1, 16)]

def now_iso():
    return datetime.utcnow().isoformat()

def generate_call_id():
    return str(random.randint(1000, 999999))

def generate_customer_id():
    return f"C{random.randint(1000, 9999)}"

def generate_received_event():
    return {
        "call_id": generate_call_id(),
        "agent_id": None,
        "queue": random.choice(QUEUES),
        "event": "call_received",
        "customer_id": generate_customer_id(),
        "timestamp": now_iso(),
        "wait_seconds": 0,
        "service_seconds": 0,
        "status": "waiting"
    }

def generate_answered_event(received_event):
    wait_seconds = random.randint(5, 120)
    answered_time = datetime.utcnow() + timedelta(seconds=wait_seconds)

    return {
        "call_id": received_event["call_id"],
        "agent_id": random.choice(AGENTS),
        "queue": received_event["queue"],
        "event": "call_answered",
        "customer_id": received_event["customer_id"],
        "timestamp": answered_time.isoformat(),
        "wait_seconds": wait_seconds,
        "service_seconds": 0,
        "status": "in_service"
    }

def generate_finished_event(answered_event):
    service_seconds = random.randint(60, 900)
    finished_time = datetime.fromisoformat(answered_event["timestamp"]) + timedelta(seconds=service_seconds)

    return {
        "call_id": answered_event["call_id"],
        "agent_id": answered_event["agent_id"],
        "queue": answered_event["queue"],
        "event": "call_finished",
        "customer_id": answered_event["customer_id"],
        "timestamp": finished_time.isoformat(),
        "wait_seconds": answered_event["wait_seconds"],
        "service_seconds": service_seconds,
        "status": "closed"
    }

def generate_pause_event():
    return {
        "call_id": None,
        "agent_id": random.choice(AGENTS),
        "queue": None,
        "event": "agent_pause",
        "customer_id": None,
        "timestamp": now_iso(),
        "wait_seconds": 0,
        "service_seconds": 0,
        "status": "paused"
    }