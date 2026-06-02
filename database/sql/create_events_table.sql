CREATE TABLE events (
    id SERIAL PRIMARY KEY,

    call_id VARCHAR(50),
    customer_id VARCHAR(50),

    agent_id VARCHAR(20),

    queue VARCHAR(50),

    event_type VARCHAR(50),

    event_timestamp TIMESTAMP,

    wait_seconds INTEGER,

    service_seconds INTEGER,

    status VARCHAR(30),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);