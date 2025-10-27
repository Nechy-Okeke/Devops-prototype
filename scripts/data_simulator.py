#!/usr/bin/env python3
# SWEN Prototype: Data Simulator
# Generates dynamic cost and latency data for AWS and Alibaba Cloud

import json
import time
import random
import os

# File to store telemetry data
TELEMETRY_FILE = "telemetry.json"

def generate_telemetry():
    """Generate simulated telemetry data"""
    # Base costs (vary slightly over time)
    base_aws_cost = 0.10  # $ per hour
    base_ali_cost = 0.08  # $ per hour

    # Add random variation
    aws_cost = base_aws_cost + random.uniform(-0.02, 0.02)
    ali_cost = base_ali_cost + random.uniform(-0.02, 0.02)

    # Latency (inversely related to cost sometimes)
    aws_latency = 50 + random.uniform(-10, 10)  # ms
    ali_latency = 45 + random.uniform(-10, 10)  # ms

    # Credits (decrease over time)
    aws_credits = max(0, 100 - time.time() % 1000 / 10)  # Simulate decreasing credits
    ali_credits = max(0, 120 - time.time() % 1200 / 10)

    return {
        "timestamp": time.time(),
        "aws": {
            "cost_per_hr": round(aws_cost, 4),
            "latency_ms": round(aws_latency, 2),
            "credits": round(aws_credits, 2)
        },
        "alibaba": {
            "cost_per_hr": round(ali_cost, 4),
            "latency_ms": round(ali_latency, 2),
            "credits": round(ali_credits, 2)
        }
    }

def main():
    """Main simulation loop"""
    print("Starting SWEN Data Simulator...")
    print("Generating telemetry data every 10 seconds.")
    print("Press Ctrl+C to stop.")

    while True:
        telemetry = generate_telemetry()

        # Save to file
        with open(TELEMETRY_FILE, 'w') as f:
            json.dump(telemetry, f, indent=2)

        print(f"Updated telemetry: AWS cost=${telemetry['aws']['cost_per_hr']}/hr, "
              f"Ali cost=${telemetry['alibaba']['cost_per_hr']}/hr")

        time.sleep(10)  # Update every 10 seconds

if __name__ == "__main__":
    main()
