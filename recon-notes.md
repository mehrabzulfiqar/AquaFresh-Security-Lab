# AquaFresh Portal - Reconnaissance Notes

## 1. Portal Pages

| Page | URL | Description |
|---|---|---|
| Login | / | User authentication |
| Orders | /orders | Customer orders list |
| Order Details | /order/<id> | Individual order information |
| Logout | /logout | Clears session |

## 2. Input Fields

Login Page:
- Username
- Password
- HTTP Method: POST

Orders Page:
- No search input found.

Order Details:
- Order ID is provided through the URL.

## 3. Navigation Links

- Login redirects to /orders after successful authentication.
- Orders page contains View Order links.
- Order details page contains Back to Orders.
- Logout redirects to login.

## 4. Technology Observations

- Python Flask
- Werkzeug development server
- Docker container
- Session-based authentication

## 5. Initial Security Observations

- Hardcoded secret key found.
- Hardcoded demo credentials found.
- Security response headers missing.
- Session cookie Secure attribute is False.
- Session cookie HttpOnly attribute is True.
- SameSite attribute not specified.
- Order-level ownership verification not visible in the reviewed code.
- SQL queries were not identified in app.py.

## 6. Scope

Testing was performed only on the local isolated AquaFresh lab.
No external systems or real customer data were tested.

## Scope Clarification

The URL http://172.18.0.2:5000 is the private container IP address of the AquaFresh lab running on my own Docker internal network. It is not a real public website or third-party system. All testing was performed within this isolated lab environment.
