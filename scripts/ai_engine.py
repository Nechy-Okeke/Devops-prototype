#!/usr/bin/env python3
# SWEN Prototype: AI-Ops Engine
# Analyzes telemetry data and makes routing decisions

import json
import time
import os
import subprocess
from git import Repo

# Files and paths
TELEMETRY_FILE = "telemetry.json"
TFVARS_FILE = "infra/terraform/terraform.tfvars"
REPO_PATH = "."

def load_telemetry():
    """Load current telemetry data"""
    try:
        with open(TELEMETRY_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("Telemetry file not found. Run data_simulator.py first.")
        return None

def calculate_optimal_cloud(telemetry):
    """Simple AI logic: Choose cloud with lowest effective cost"""
    aws = telemetry['aws']
    ali = telemetry['alibaba']

    # Effective cost = cost per hour / credits remaining (higher credits reduce effective cost)
    aws_effective = aws['cost_per_hr'] / max(aws['credits'], 0.01)  # Avoid division by zero
    ali_effective = ali['cost_per_hr'] / max(ali['credits'], 0.01)

    if ali_effective < aws_effective:
        return "alibaba", f"Alibaba has lower effective cost (${ali_effective:.4f} vs ${aws_effective:.4f})"
    else:
        return "aws", f"AWS has lower effective cost (${aws_effective:.4f} vs ${ali_effective:.4f})"

def update_terraform_vars(optimal_cloud):
    """Update terraform.tfvars with new optimal cloud"""
    tfvars_content = f'# Auto-updated by AI Engine\noptimal_cloud = "{optimal_cloud}"\naws_region = "us-east-1"\n'

    with open(TFVARS_FILE, 'w') as f:
        f.write(tfvars_content)

    print(f"Updated {TFVARS_FILE} to deploy to {optimal_cloud}")

def commit_changes(repo, optimal_cloud, reason):
    """Commit changes to ai-recommendation branch"""
    try:
        # Create/switch to ai-recommendation branch
        if 'ai-recommendation' not in [b.name for b in repo.branches]:
            repo.git.checkout('-b', 'ai-recommendation')
        else:
            repo.git.checkout('ai-recommendation')

        # Add and commit changes
        repo.git.add(TFVARS_FILE)
        commit_msg = f"AI: Rerouted to {optimal_cloud}. {reason}"
        repo.git.commit('-m', commit_msg)

        # Push to remote
        repo.git.push('origin', 'ai-recommendation')

        print(f"Committed and pushed changes: {commit_msg}")

    except Exception as e:
        print(f"Git operation failed: {e}")

def main():
    """Main AI engine loop"""
    print("Starting SWEN AI-Ops Engine...")
    print("Analyzing telemetry every 30 seconds.")
    print("Press Ctrl+C to stop.")

    repo = Repo(REPO_PATH)
    last_optimal = None

    while True:
        telemetry = load_telemetry()
        if not telemetry:
            time.sleep(5)
            continue

        optimal_cloud, reason = calculate_optimal_cloud(telemetry)

        if optimal_cloud != last_optimal:
            print(f"Optimal cloud changed to {optimal_cloud}: {reason}")
            update_terraform_vars(optimal_cloud)
            commit_changes(repo, optimal_cloud, reason)
            last_optimal = optimal_cloud
        else:
            print(f"No change needed. Current optimal: {optimal_cloud}")

        time.sleep(30)  # Check every 30 seconds

if __name__ == "__main__":
    main()
