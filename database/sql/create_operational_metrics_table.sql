CREATE TABLE operational_metrics (
    id SERIAL PRIMARY KEY,

    metric_timestamp TIMESTAMP,

    total_calls INTEGER,

    active_agents INTEGER,

    calls_waiting INTEGER,

    abandoned_calls INTEGER,

    avg_wait_seconds NUMERIC(10,2),

    avg_service_seconds NUMERIC(10,2),

    sla_percentage NUMERIC(5,2)
);