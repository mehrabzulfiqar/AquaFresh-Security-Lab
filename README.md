# AquaFresh Water Deliery - Security Testing Lab
## Project Overview
This is a sample web application created for cybersecurity training.
## Project Scope 
- Test only the local AquaFresh lab.
- Use generated sample customer data.
- No real customer information is used.
- No external website or systems will be tested.

## Technologies 
- Kali Linux
- Docker 
- Python 
- Flask
- Git

## Application Features
- Customer orders list
- Order details page 
- Sample customer data

## Purpose 
To build an isolated lab, identify security weaknesses, fix them, and perform retesting.
 

## How to Build the Docker Image

Run:

sudo docker build -t aquafresh-lab .

## Lab Network

Create an isolated internal network:

sudo docker network create --internal aquafresh-net

## Start the Container

sudo docker run -d --name aquafresh-container --network aquafresh-net aquafresh-lab

## Isolation Verification

The Docker network is configured as internal to restrict external network access.

## Sample Login

Username: admin
Password: demo123
