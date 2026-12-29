# AquaFresh Water Delivery - Security Testing Lab

## Project Overview

This is a sample web application created for cybersecurity testing.

## Project Scope

- Test only the local AquaFresh lab.
- Use generated sample customer data.
- No real customer information is used.
- No external websites or systems will be tested.
- All testing will be performed within the authorized lab environment.

## Technologies Used

- Kali Linux
- Docker
- Python
- Flask
- Git
- GitHub

## Application Features

- Login page
- Customer orders list
- Order details page
- Sample customer data
- Logout option

## Sample Login Credentials

- Username: admin
- Password: Configured securely using environment variables
## Project Structure

AquaFresh-Lab/

- app.py
- Dockerfile
- README.md
- requirements.txt
- templates/
  - login.html
  - index.html
  - detail.html
- static/

## How to Build the Docker Image

Run this command in the project directory:

sudo docker build -t aquafresh-lab .

## Lab Network Setup

Create an isolated internal Docker network:

sudo docker network create --internal aquafresh-net

## Start the Container

Run the application container:

sudo docker run -d --name aquafresh-container --network aquafresh-net aquafresh-lab

## Application Verification


The Flask application was tested inside the Docker container.

The application responded successfully with HTTP 200 OK when accessed through its container IP address on port 5000.

## Access the Application

Check the current container IP address using:

sudo docker inspect aquafresh-container

Use the current container IP address with port 5000 to access the application from the lab environment.

Note: The container IP address may change if the container is recreated.

## Virtual Machine Snapshot

A VirtualBox snapshot named AquaFresh-Lab-Before-Testing was created before security testing.

## Project Purpose

The objective is to build an isolated lab environment for cybersecurity testing using a sample application.

## Important Note

This project is intended only for educational purposes and authorized testing within the local lab environment.

## Portal URL

http://172.18.0.2:5000

The AquaFresh sample portal was successfully opened in Firefox.
The login page, orders list, and order details were verified.

## Snapshot

Snapshot Name: AquaFresh-Lab-Before-Testing

The snapshot was created before security testing.
## Portal Access Verification

The AquaFresh portal was opened successfully in Firefox inside the Kali Linux virtual machine at http://172.18.0.2:5000. It was not accessed directly from the Windows host browser.

## Network Isolation Verification

The AquaFresh container is attached to the internal Docker bridge network `aquafresh-net`.

**Network Configuration:**
- Network Driver: bridge
- Internal: true
- Container IP: 172.18.0.2

**DNS Test (from inside the container):**
- Target: https://example.com
- Result: Temporary failure in name resolution
- Observation: DNS lookup failed.

**Gateway Connectivity Test (from inside the container):**
- Target: 10.0.2.2
- Result: 101 (Connection not established)

**External IP Connectivity Test (from inside the container):**
- Target: 8.8.8.8

- Result: 101 (Connection not established)

All connectivity tests were executed from inside the AquaFresh Docker container using `docker exec`. The tested connections could not be established, and the external DNS lookup failed.

## Security Assessment - Task 2

The AquaFresh portal was reviewed within the local isolated lab environment.

### Areas Reviewed

- Portal pages and navigation
- Login authentication
- Session cookie configuration
- HTTP security response headers
- Order access controls
- Application source code

### Security Findings

The assessment identified the following observations:

1. Hardcoded Flask Secret Key — OWASP A02: Cryptographic Failures.
2. Hardcoded Admin Login Credentials — OWASP A07: Identification and Authentication Failures.
3. Missing Security Headers — OWASP A05: Security Misconfiguration.
4. Session Cookie Configuration — OWASP A05: Security Misconfiguration.
5. Missing Order-Level Authorization Check — OWASP A01: Broken Access Control.
### Testing Limitations

- SQL injection was not confirmed.
- Unauthenticated order access was redirected to the login page.
- Customer-level cross-customer access was not demonstrated because separate customer accounts were unavailable.
- No external systems were tested.

### Evidence

Screenshots 01-28 are uploaded in the repository root. Supporting evidence notes are available in the Evidence folder.

Detailed findings and recommendations are documented in `findings.md`.

Portal mapping and reconnaissance observations are documented in `recon-notes.md`.

All testing was conducted within the authorized local isolated lab.

## Final Security Assessment

The final penetration testing report is available here:

[Download Final Penetration Testing Report](reports/AquaFresh_Final_Penetration_Testing_Report.pdf)

Detailed findings, remediation recommendations, CVSS assessment status, and retest results are documented in `findings.md`.

## Demo Video

The project demonstration video (2 minutes 4 seconds) is available here:

[AquaFresh Security Demo](AquaFresh_Security_Demo.mp4)

## Retest Evidence

Supporting evidence files include:

- `evidence-finding2-after.txt`
- `evidence-finding3-after.txt`
- `evidence-finding4-after.txt`
- `evidence-finding5-admin-retest.txt`
- `finding2-invalid-login.png`
- `finding3-iframe-retest.png`

All tests were performed against the local sample application.
