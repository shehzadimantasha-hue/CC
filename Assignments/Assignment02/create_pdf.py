from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak
)

output = "Assignment02_Solution.pdf"
doc = SimpleDocTemplate(output, pagesize=A4)
styles = getSampleStyleSheet()
story = []

story.append(Spacer(1, 1*inch))
story.append(Paragraph(
    "Assignment 02: Multi-Tier Web Stack with Terraform and Nginx",
    styles["Title"]
))
story.append(Spacer(1, 0.5*inch))

details = [
    ["Student Name", "Mantasha Shehzadi"],
    ["Registration Number", "FA24B1-SE-033"],
    ["Course", "Cloud Computing"],
    ["GitHub Username", "shehzadimantasha-hue"],
]
table = Table(details, colWidths=[2*inch, 4*inch])
table.setStyle(TableStyle([
    ("GRID", (0,0), (-1,-1), 1, colors.grey),
    ("PADDING", (0,0), (-1,-1), 10),
]))
story.append(table)
story.append(PageBreak())

def section(title, content):
    story.append(Paragraph(title, styles["Heading2"]))
    story.append(Paragraph(content, styles["BodyText"]))
    story.append(Spacer(1, 12))
section(
    "1. Project Overview",
    "This project deploys a multi-tier web infrastructure on AWS using Terraform. "
    "Nginx works as an HTTPS reverse proxy and distributes requests across three "
    "Apache backend servers."
)

section(
    "2. Architecture",
    "The infrastructure contains one VPC, one public subnet, an Internet Gateway, "
    "one Nginx proxy, and three Apache servers. Web-1 and web-2 are primary servers, "
    "while web-3 is configured as the backup server.<br/><br/>"
    "VPC CIDR: 10.0.0.0/16<br/>"
    "Subnet CIDR: 10.0.10.0/24<br/>"
    "AWS Region: ap-southeast-1 (Singapore)<br/>"
    "Availability Zone: ap-southeast-1a"
)

section(
    "3. AWS Configuration",
    "Operating System: Amazon Linux 2023<br/>"
    "Instance Type: t3.micro<br/>"
    "Reverse Proxy: Nginx<br/>"
    "Backend Servers: Apache HTTP Server<br/>"
    "HTTP Port: 80<br/>HTTPS Port: 443<br/>"
    "Nginx URL: https://13.229.76.18/<br/>"
    "The HTTPS certificate is self-signed."
)

section(
    "4. Terraform Implementation",
    "Terraform modules were used for networking, security, and webserver resources. "
    "The main commands were terraform init, terraform fmt -recursive, "
    "terraform validate, terraform plan, terraform apply, and terraform output."
)

section(
    "5. Deployment Result",
    "Terraform deployment completed successfully: "
    "<b>15 resources added, 0 changed, and 0 destroyed.</b> "
    "The infrastructure was deployed in the Singapore AWS region."
)
section(
    "6. Testing and Verification",
    "<b>Load balancing:</b> Requests were distributed between web-1 and web-2.<br/>"
    "<b>Backup server:</b> After stopping both primary servers, web-3 handled requests.<br/>"
    "<b>Cache:</b> Cache MISS and HIT responses were verified.<br/>"
    "<b>HTTPS:</b> HTTPS access and the SSL certificate were tested.<br/>"
    "<b>HTTP redirect:</b> HTTP requests redirected to HTTPS.<br/>"
    "<b>Security headers:</b> Response security headers were checked.<br/>"
    "<b>Rate limiting:</b> Requests exceeding the configured limit were restricted.<br/>"
    "<b>Health check:</b> The health-check script reported all three backends UP.<br/>"
    "<b>Error pages:</b> Custom 404 and 502 error pages were tested."
)

section(
    "7. Troubleshooting",
    "During configuration, Nginx reported a types hash warning. "
    "This was addressed by configuring types_hash_max_size. "
    "The Nginx configuration was then tested successfully using nginx -t. "
    "Services were restarted or reloaded after configuration changes."
)

section(
    "8. Cleanup",
    "After completing testing and saving the required evidence, "
    "Terraform destroy will be used to remove AWS resources. "
    "The final cleanup screenshots and Terraform state verification "
    "will be added after cleanup is completed."
)

section(
    "9. Conclusion",
    "This assignment provided practical experience with Terraform, AWS EC2, "
    "VPC networking, security groups, Nginx reverse proxy, Apache web servers, "
    "HTTPS, caching, load balancing, backup configuration, and infrastructure testing."
)
import os
from reportlab.platypus import Image

screenshots_dir = "screenshots"

story.append(PageBreak())
story.append(Paragraph("10. Screenshot Evidence", styles["Heading1"]))
story.append(Spacer(1, 12))

for filename in sorted(os.listdir(screenshots_dir)):
    if filename.lower().endswith(".png"):
        path = os.path.join(screenshots_dir, filename)
        story.append(Paragraph(filename.replace("_", " "), styles["Heading3"]))
        picture = Image(path, width=6.3*inch, height=4.2*inch,
                        kind="proportional")
        story.append(picture)
        story.append(Spacer(1, 12))
        story.append(PageBreak())

doc.build(story)
print("PDF created:", output)
