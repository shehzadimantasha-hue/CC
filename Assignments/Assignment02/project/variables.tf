

terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }

    http = {
      source  = "hashicorp/http"
      version = "~> 3.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

variable "aws_region" {
  description = "AWS region for deploying the infrastructure"
  type        = string
  default     = "ap-southeast-1"
}

variable "availability_zone" {
  description = "Availability Zone for the public subnet and EC2 instances"
  type        = string
  default     = "ap-southeast-1a"
}

variable "ami_id" {
  description = "Amazon Linux 2023 x86-64 AMI ID in Singapore"
  type        = string
}

variable "vpc_cidr_block" {
  description = "CIDR block for the assignment VPC"
  type        = string

  validation {
    condition     = can(cidrnetmask(var.vpc_cidr_block))
    error_message = "The VPC CIDR must be a valid IPv4 CIDR block."
  }
}

variable "subnet_cidr_block" {
  description = "CIDR block for the public subnet within the VPC"
  type        = string

  validation {
    condition = (
      can(cidrnetmask(var.subnet_cidr_block)) &&
      can(cidrnetmask(var.vpc_cidr_block))
    )
    error_message = "The subnet and VPC CIDRs must be valid IPv4 CIDR blocks."
  }
}

variable "env_prefix" {
  description = "Unique environment prefix for naming and tagging AWS resources"
  type        = string
}

variable "instance_type" {
  description = "EC2 instance type for Nginx and Apache servers"
  type        = string
  default     = "t3.micro"
}

variable "public_key" {
  description = "Path to the SSH public key file in the Codespace"
  type        = string
}

variable "backend_servers" {
  description = "List of three Apache backend servers"
  type = list(object({
    name        = string
    suffix      = string
    script_path = string
  }))

  validation {
    condition = (
      length(var.backend_servers) == 3 &&
      length(distinct([for server in var.backend_servers : server.name])) == 3 &&
      toset([for server in var.backend_servers : server.name]) == toset(["web-1", "web-2", "web-3"])
    )
    error_message = "Exactly three backends with distinct names web-1, web-2, and web-3 are required."
  }
}
