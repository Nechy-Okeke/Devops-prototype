#!/usr/bin/env python3
# SWEN Prototype: Health Check Endpoint
# Simple Flask app providing /healthz endpoint

from flask import Flask, jsonify
import json
import os

app = Flask(__name__)

@app.route('/healthz')
def healthz():
    """Health check endpoint returning current cloud and region"""
    try:
        # Read current terraform vars to get optimal cloud
        tfvars_file = "infra/terraform/terraform.tfvars"
        current_cloud = "unknown"

        if os.path.exists(tfvars_file):
            with open(tfvars_file, 'r') as f:
                for line in f:
                    if line.startswith('optimal_cloud'):
                        current_cloud = line.split('"')[1]
                        break

        # Load telemetry data
        telemetry_file = "telemetry.json"
        telemetry = {}
        if os.path.exists(telemetry_file):
            with open(telemetry_file, 'r') as f:
                telemetry = json.load(f)

        return jsonify({
            "status": "healthy",
            "current_cloud": current_cloud,
            "region": "us-east-1" if current_cloud == "aws" else "cn-hangzhou",
            "telemetry_timestamp": telemetry.get("timestamp", 0)
        })
    except Exception as e:
        return jsonify({
            "status": "unhealthy",
            "error": str(e)
        }), 500

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
