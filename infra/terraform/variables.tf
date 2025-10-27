# Variables for Terraform configuration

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
