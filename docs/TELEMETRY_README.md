# Telemetry Data Pipeline

## Overview
The telemetry system simulates live cost and latency data for AWS and Alibaba Cloud, feeding into the AI engine and dashboard.

## Data Structure
The `telemetry.json` file contains:
```json
{
  "timestamp": 1638360000.0,
  "aws": {
    "cost_per_hr": 0.1023,
    "latency_ms": 52.45,
    "credits": 95.67
  },
  "alibaba": {
    "cost_per_hr": 0.0789,
    "latency_ms": 47.12,
    "credits": 110.34
  }
}
```

## Data Sources
- **Cost per hour**: Simulated hourly compute costs with random variation
- **Latency**: Simulated network latency in milliseconds
- **Credits**: Simulated cloud credits that decrease over time

## Refresh Mechanism
- Data is generated every 10 seconds by `scripts/data_simulator.py`
- AI engine reads data every 30 seconds and makes decisions
- Dashboard polls the JSON file for real-time updates

## Integration
- AI Engine: Uses cost/credits ratio for routing decisions
- Dashboard: Displays all metrics with live updates
- GitOps: Triggers infrastructure changes based on decisions
