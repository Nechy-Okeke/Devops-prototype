# SWEN Prototype: Multi-Cloud IaC with Terraform
# This simulates a hybrid setup with AWS and Alibaba Cloud (using null provider for Alibaba simulation)

terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    null = {
      source  = "hashicorp/null"
      version = "~> 3.0"
    }
  }
}

# AWS Provider
provider "aws" {
  region = var.aws_region
}

# Alibaba Cloud Simulation (using null provider)
provider "null" {
  # No configuration needed for simulation
}

# Variables
variable "optimal_cloud" {
  description = "The cloud to deploy to (aws or alibaba)"
  type        = string
  default     = "aws"
}

variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

# AWS Resources (deployed if optimal_cloud == "aws")
resource "aws_instance" "swen_workload" {
  count         = var.optimal_cloud == "aws" ? 1 : 0
  ami           = "ami-0c55b159cbfafe1d0"  # Amazon Linux 2 AMI
  instance_type = "t2.micro"

  tags = {
    Name = "SWEN-Workload-AWS"
  }
}

# Alibaba Cloud Simulation (using null resource)
resource "null_resource" "swen_workload_alibaba" {
  count = var.optimal_cloud == "alibaba" ? 1 : 0

  provisioner "local-exec" {
    command = "echo 'Simulating Alibaba Cloud deployment for SWEN workload'"
  }
}

# Output current deployment
output "current_cloud" {
  value = var.optimal_cloud
}

output "aws_instance_id" {
  value = var.optimal_cloud == "aws" ? aws_instance.swen_workload[0].id : null
}
