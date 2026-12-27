# Project 9 – Security Practices

## 1. AWS Credentials
- AWS credentials must never be committed to GitHub.
- Use AWS CLI authentication to access AWS services.
- Never store permanent access keys or passwords in project files.

## 2. Terraform Security
- Terraform state files must not be committed.
- Real terraform.tfvars files must remain private.
- Review Terraform plans before applying infrastructure changes.
- Use least-privilege security group rules.

## 3. S3 Backup Security
- The backup bucket must remain private.
- S3 Block Public Access must be enabled.
- Bucket versioning must be enabled to preserve previous object versions.
- Backup objects must not be publicly accessible.

## 4. Backup Integrity
- Generate SHA-256 checksums for backed-up application files.
- Store file paths and checksums in the backup manifest.
- Verify checksums after restoration.
- Reject restoration when integrity verification fails.

## 5. GitHub Repository Safety
- Keep private keys, credentials, secrets, and generated backup archives out of Git.
- Use the project .gitignore file.
- Review staged files before every commit.
- Use feature branches and Pull Requests for changes.

## 6. Cleanup
- Destroy temporary compute infrastructure after testing.
- Preserve required backup evidence until validation is complete.
- Verify that chargeable resources are removed after project completion.
