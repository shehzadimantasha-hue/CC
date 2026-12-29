
variable "vpc_id" {
  description = "ID of the VPC created in the root configuration"
  type        = string
}

variable "default_route_table_id" {
  description = "ID of the VPC main default route table"
  type        = string
}

variable "subnet_cidr_block" {
  description = "CIDR block for the public subnet"
  type        = string
}

variable "availability_zone" {
  description = "Availability Zone for the public subnet"
  type        = string
}

variable "env_prefix" {
  description = "Environment prefix for resource naming"
  type        = string
}
