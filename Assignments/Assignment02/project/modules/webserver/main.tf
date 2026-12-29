resource "aws_key_pair" "server_key" {
  key_name   = "${var.env_prefix}-${var.instance_suffix}-key"
  public_key = file(pathexpand(var.public_key))

  tags = merge(var.common_tags, {
    Name = "${var.env_prefix}-${var.instance_suffix}-key"
  })
}

resource "aws_instance" "server" {
  ami                         = var.ami_id
  instance_type               = var.instance_type
  availability_zone           = var.availability_zone
  subnet_id                   = var.subnet_id
  vpc_security_group_ids      = [var.security_group_id]
  associate_public_ip_address = true
  key_name                    = aws_key_pair.server_key.key_name

  metadata_options {
    http_endpoint = "enabled"
    http_tokens   = "required"
  }

  user_data = templatefile("${path.root}/${var.script_path}", {
    server_name = var.instance_name
    server_role = var.instance_name == "web-3" ? "Backup" : "Primary"
    backend1_ip = lookup(var.backend_ips, "web-1", "127.0.0.1")
    backend2_ip = lookup(var.backend_ips, "web-2", "127.0.0.1")
    backend3_ip = lookup(var.backend_ips, "web-3", "127.0.0.1")
  })

  tags = merge(var.common_tags, {
    Name = "${var.env_prefix}-${var.instance_name}"
  })
}
