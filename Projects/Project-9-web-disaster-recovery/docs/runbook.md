# Project 9 – Disaster Recovery Runbook

## 1. Purpose
This runbook describes the planned deployment, backup, recovery, verification, and cleanup procedures.

## 2. Deployment
1. Configure the required Terraform variables.
2. Run Terraform formatting and validation.
3. Review the Terraform execution plan.
4. Apply the infrastructure configuration.
5. Configure the web servers using Ansible.
6. Verify the Nginx gateway and backend health.

## 3. Backup
1. Record the deployed application version.
2. Generate a content manifest with SHA-256 checksums.
3. Archive application content and selected configuration files.
4. Upload the archive to the private versioned S3 bucket.
5. Record the backup timestamp and S3 object name.

## 4. Disaster Recovery
1. Identify and select the required backup object.
2. Record the recovery point.
3. Destroy only the compute infrastructure.
4. Preserve the S3 backup bucket and Terraform state.
5. Recreate the infrastructure using Terraform.
6. Restore the selected backup using Ansible.
7. Validate checksums and Nginx configuration.
8. Verify application health and record RTO/RPO.

## 5. Cleanup
1. Capture all required screenshots.
2. Remove resources that prevent safe destruction, if applicable.
3. Run Terraform destroy for each environment and workspace.
4. Verify that chargeable resources have been removed.
5. Keep only source code, sanitized documentation, and evidence in GitHub.

## 6. Results
Actual commands, resource names, recovery measurements, and verification results will be added after testing.
