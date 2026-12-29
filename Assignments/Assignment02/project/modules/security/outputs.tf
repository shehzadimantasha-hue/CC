
output "nginx_sg_id" {
  description = "Security group ID for the Nginx proxy"
  value       = aws_security_group.nginx.id
}

output "backend_sg_id" {
  description = "Security group ID for Apache backend servers"
  value       = aws_security_group.backend.id
}
