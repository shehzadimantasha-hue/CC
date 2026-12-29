
variable "vpc_id" {
  description = "ID of the VPC where security groups will be created"
  type        = string
}

variable "env_prefix" {
  description = "Environment prefix for security group names"
  type        = string
}

variable "my_ip" {
  description = "Public IPv4 address of the Codespace with /32 prefix"
  type        = string
}
