# SWEN DevOps Prototype: Self-Healing, Cost-Optimizing Cloud Backbone

This repository contains the prototype for SWEN's intelligent GitOps + AIOps system that autonomously routes workloads across multi-cloud environments (AWS and Alibaba Cloud) for optimal cost, latency, and performance.

## Overview

The prototype demonstrates:
- **IaC + GitOps Foundation**: Infrastructure defined and deployed via Terraform and Argo CD.
- **AI-Driven Optimization**: A simple AI engine that learns cost/performance patterns and routes workloads.
- **Telemetry-Driven Observability**: Live dashboard showing metrics, costs, and routing decisions.

## Architecture

- **IaC**: Terraform for multi-cloud resource management.
- **GitOps**: Argo CD for automated deployments.
- **AI Engine**: Python script for cost-latency analysis and routing decisions.
- **Observability**: Grafana for live telemetry dashboard.
- **Data Simulation**: Python script generating dynamic cost/latency data.

## Deliverables

- [Public Git Repo](https://github.com/Nechy-Okeke/Devops-prototype.git)
- Live Dashboard: [Grafana URL] (to be added)
- /healthz Endpoint: [URL] (to be added)
- Video Demo: [Link] (to be added)

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone https://github.com/Nechy-Okeke/Devops-prototype.git
   cd Devops-prototype
   ```

2. Install dependencies (Terraform, Python, etc.) as per Day 1-3 guides.

3. Follow the Day-by-Day build process in the docs folder.

## Directory Structure

- `infra/terraform/`: Terraform modules and configurations.
- `app/`: Kubernetes manifests and application code.
- `scripts/`: Python scripts for AI engine and data simulation.
- `docs/`: Documentation, diagrams, and runbooks.

## Evaluation Criteria Met

- Infrastructure-as-Code: Modular Terraform setup.
- GitOps Pipeline: Argo CD for automated deploys.
- AI Engine: Cost-latency routing logic.
- Live Telemetry: Grafana dashboard with real-time updates.
- Dashboard UX: Clear visualizations for engineers and executives.
- FinOps Governance: Policies and cost insights.
- AI-Human Collaboration: Documented in AI_LOG.md.

For detailed build steps, see the docs folder.
