# Project 9 – Web Infrastructure Disaster Recovery and Restore Validation

## 1. Project Overview
This project demonstrates deployment, backup, destruction, rebuilding, and restoration of a web infrastructure using AWS, Terraform, Ansible, Bash, and a private versioned Amazon S3 bucket.

## 2. Architecture
The planned infrastructure includes:
- One Nginx gateway EC2 instance.
- Two backend EC2 instances.
- A VPC with appropriate networking and security groups.
- A private S3 bucket with versioning for application backups.
- Terraform for infrastructure provisioning.
- Ansible and Bash for configuration, backup, and recovery.

## 3. Project Structure
- `terraform/` – Terraform root configuration and reusable modules.
- `ansible/` – Ansible roles for web deployment, backup, and restoration.
- `scripts/` – Backup, rebuild, and restore scripts.
- `backups/` – Example backup manifest only; actual backup archives are stored in S3.
- `screenshots/` – Project implementation evidence.
- `docs/` – Runbook and technical documentation.
- `report/` – Final project report.

## 4. Prerequisites
- AWS CLI
- Terraform
- Ansible
- Git
- Python
- SSH client

## 5. Deployment and Recovery
Deployment, backup, disaster recovery, verification, and cleanup instructions will be documented as implementation progresses.

## 6. Security
- Keep AWS credentials and private keys out of Git.
- Do not commit Terraform state or real terraform.tfvars files.
- Keep the backup bucket private and enable versioning.
- Back up only application content and selected configuration files.

## 7. Evidence and Final Report
Screenshots and the final PDF report will be added after implementation and testing.

## Security Documentation

Security controls, credential handling, Terraform state protection, S3 backup privacy, and checksum verification practices are documented in [docs/security.md](docs/security.md).
