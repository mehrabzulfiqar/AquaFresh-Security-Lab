# AquaFresh Water Delivery - Security Testing Lab

## Project Overview

This is a sample web application created for cybersecurity training as part of an internship task.

The purpose of this project is to build an isolated lab environment for security testing.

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
- Password: demo123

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

## Isolation Verification
Docker network inspection command:

sudo docker network inspect aquafresh-net

Verified network setting:

Internal: true

External connectivity test:

sudo docker exec aquafresh-container python -c "import urllib.request; urllib.request.urlopen('https://example.com', timeout=5)"

Observed output:

Temporary failure in name resolution

The external DNS request failed during testing. This confirms that external DNS resolution was unavailable from the container during this test.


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

The objective is to build an isolated lab, identify security weaknesses in the sample application, fix verified findings, and perform retesting.

## Important Note

This project is intended only for educational purposes and authorized testing within the local lab environment.

## Portal URL

http://172.18.0.2:5000

The AquaFresh sample portal was successfully opened in Firefox.
The login page, orders list, and order details were verified.

## Snapshot

Snapshot Name: AquaFresh-Lab-Before-Testing

The snapshot was created before security testing.
## Network Isolation Verification

Docker network inspection command:

sudo docker network inspect aquafresh-net

The network configuration showed:

"Internal": true

External connectivity test command:

sudo docker exec aquafresh-container python -c "import urllib.request; urllib.request.urlopen('https://example.com', timeout=5)"

Output:

Temporary failure in name resolution

This confirms that external DNS resolution was unavailable during the test.

## Portal Access Verification

The AquaFresh portal was opened successfully in Firefox inside the Kali Linux virtual machine at http://172.18.0.2:5000. It was not accessed directly from the Windows host browser.

## Additional Network Tests

Container IP: 172.18.0.2

Gateway test (run from inside the container):
Target: 10.0.2.2
Result: 101 (Connection not established)

External IP test (run from inside the container):
Target: 8.8.8.8
Result: 101 (Connection not established)

Both tests were executed inside the AquaFresh Docker container using docker exec. The tested connections could not be established.
