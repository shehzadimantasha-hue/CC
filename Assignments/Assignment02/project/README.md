# Assignment 02: Deploy a Multi-Tier Web Stack with Terraform and Nginx

## Student Information

- **Name:** Mantasha Shehzadi
- **Registration Number:** FA24B1-SE-033
- **Course:** Cloud Computing
- **GitHub Username:** shehzadimantasha-hue
- **Repository:** https://github.com/shehzadimantasha-hue/CC

## 1. Project Overview

The purpose of this assignment is to deploy a multi-tier web infrastructure on AWS using Terraform.

The infrastructure uses an Nginx reverse proxy to distribute incoming HTTPS requests across Apache web servers.

The project demonstrates infrastructure as code, modular Terraform configuration, load balancing, caching, HTTPS, failover, security headers, rate limiting, and custom error pages.

## 2. Architecture

The infrastructure contains:

- One AWS VPC with CIDR 10.0.0.0/16.
- One public subnet with CIDR 10.0.10.0/24.
- One Internet Gateway and a default route.
- One Nginx reverse proxy EC2 instance.
- Three Apache backend EC2 instances.
- Two primary Apache servers: web-1 and web-2.
- One backup Apache server: web-3.

**Request flow:**

Client → HTTPS → Nginx Reverse Proxy → Apache Backend Servers

Nginx distributes requests across web-1 and web-2. Web-3 is configured as the backup backend and is used when the primary servers are unavailable.

## 3. AWS Configuration

| Setting | Configuration |
|---|---|
| AWS Region | ap-southeast-1 (Singapore) |
| Availability Zone | ap-southeast-1a |
| Operating System | Amazon Linux 2023 |
| Instance Type | t3.micro |
| Web Proxy | Nginx |
| Backend Servers | Apache HTTP Server |
| Infrastructure Tool | Terraform |
| HTTPS Port | 443 |
| HTTP Port | 80 |

Nginx public endpoint used during testing:

https://13.229.76.18/

The deployment uses a self-signed SSL certificate, so browsers may display a security warning.

cat >> README.md <<'EOF'
## 4. Project Structure

```text
Assignment02/
├── project/
│   ├── main.tf
│   ├── variables.tf
│   ├── locals.tf
│   ├── outputs.tf
│   ├── terraform.tfvars.example
│   ├── .terraform.lock.hcl
│   ├── README.md
│   ├── modules/
│   │   ├── networking/
│   │   ├── security/
│   │   └── webserver/
│   └── scripts/
│       ├── apache-setup.sh
│       └── nginx-setup.sh
├── screenshots/
└── Assignment02_Solution.pdf

### Step 4 — Terraform deployment

Run:

```bash
cat >> README.md <<'EOF'
## 5. Terraform Deployment

The deployment was performed using GitHub Codespaces and the AWS CLI.

The main commands used were:

```bash
terraform init
terraform fmt -recursive
terraform validate
terraform plan -out=assignment02.tfplan
terraform apply assignment02.tfplan
terraform output
## 6. Nginx and Apache Configuration

### Nginx Reverse Proxy

Nginx was configured to:

- Accept HTTPS connections.
- Redirect HTTP requests to HTTPS.
- Distribute requests between the two primary Apache servers.
- Use the third Apache server as a backup.
- Cache successful responses.
- Forward client and proxy headers.
- Display custom error pages.
- Apply request rate limiting.
- Provide a health endpoint.

### Apache Backend Servers

Three Apache servers were configured to display backend information, including their server identity and network information.

This made it possible to verify which backend handled each request.

## 7. Testing and Results

The following tests were performed on the deployed infrastructure.

| Test | Result |
|---|---|
| Terraform initialization | Successful |
| Terraform formatting and validation | Successful |
| AWS infrastructure deployment | Successful |
| Nginx service and configuration test | Successful |
| Apache backend connectivity | Successful |
| Load balancing | Requests distributed across web-1 and web-2 |
| Cache testing | MISS followed by HIT |
| Backup server failover | web-3 served requests when both primary servers were stopped |
| Primary server restoration | Successful |
| HTTPS certificate | Verified |
| HTTP to HTTPS redirect | Verified |
| Security response headers | Verified |
| Rate limiting | Excess requests returned HTTP 503 |
| Custom 404 page | Verified |
| Custom 502 page | Verified |
| Backend health check | All three backends reported UP during the recorded test |

A backend health-check script was also executed on the Nginx server. Its results were recorded in the Nginx backend health log.

## 8. Troubleshooting

The following issues and checks were relevant during deployment and testing:

- **SSH connection problems:** Verify the EC2 public IP, SSH key, and security group rules.
- **Backend connection problems:** Check Apache service status, private IP addresses, and security group access.
- **Nginx configuration errors:** Run `sudo nginx -t` before reloading Nginx.
- **HTTPS browser warning:** The deployment uses a self-signed certificate, which is not automatically trusted by browsers.
- **HTTP 503 responses:** These can occur when the configured rate limit is exceeded.
- **Backend failover:** Verify that the primary servers are unavailable and that the backup server is reachable.

## 9. Screenshots and Evidence

The `screenshots/` directory contains evidence organized by assignment task.

- **Task 1:** Terraform variables, locals, networking module, security module, and project structure.
- **Task 2:** Main Terraform configuration and webserver module files.
- **Task 3:** Apache and Nginx setup scripts and backend webpage.
- **Task 4:** Terraform initialization, validation, plan, apply, outputs, and AWS resource screenshots.
- **Task 5:** Load balancing, caching, failover, SSL, security headers, logs, and server restoration.
- **Task 6:** Custom error pages, rate limiting, and backend health-check evidence.
- **Task 7:** Terraform destruction and AWS cleanup evidence.

## 10. Resource Cleanup

AWS resources can incur charges while running. After completing the tests and saving the required evidence, the infrastructure must be destroyed.

From the Terraform project directory, run:

```bash
terraform destroy
Review the proposed changes and confirm the operation by entering yes.

After destruction, verify that the EC2 instances and other Terraform-managed resources have been removed. Also verify that the Terraform state contains no remaining managed resources.

## 11. Conclusion

This assignment provided practical experience in deploying and managing cloud infrastructure using Terraform. It demonstrated how Nginx can act as a reverse proxy for multiple Apache servers and how caching, HTTPS, load balancing, failover, rate limiting, and custom error handling improve a web infrastructure.

The project also demonstrated the importance of validating infrastructure, testing failure scenarios, maintaining deployment evidence, and cleaning up cloud resources after completion.
