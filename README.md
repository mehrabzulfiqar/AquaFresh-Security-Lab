# AquaFresh Water Delivery - Security Testing Lab
## Project Overview

This is a sample web application created for cybersecurity training.
## Project Scope

- Test only the local AquaFresh lab.
- Use generated sample customer data.
- No real customer information is used.
- No external websites or systems will be tested.
## Technologies

- Kali Linux
- Docker
- Python
- Flask
- Git
## Application Features

- Login page
- Customer orders list
- Order details page
- Sample customer data
## Purpose

To build an isolated lab, identify security weaknesses, fix them, and perform retesting.

## How to Build the Docker Image

Run:

```bash
sudo docker build -t aquafresh-lab .

## Lab Network

Create an isolated internal network:

```bash
sudo docker network create --internal aquafresh-net
## Start the Container

```bash
sudo docker run -d --name aquafresh-container --network aquafresh-net aquafresh-lab
## Isolation Verification

The Docker network is configured as internal to restrict external network access.
## Sample Login

- Username: `admin`
- Password: `demo123`
## Access the Application

Open the container IP address in your browser:

http://172.18.0.2:5000
## Important Note

The container IP address may change after restarting the container.
Check the current IP using:

```bash
sudo docker inspect aquafresh-container

