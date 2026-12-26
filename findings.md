# AquaFresh Security Assessment - Findings

## Finding 1: Hardcoded Secret Key

Evidence:
app.py line 4 contains a hardcoded Flask secret key.
Evidence type: Source-code review (app.py, line 4).
Observation: A fixed secret key is assigned directly in the application code.
Note: No HTTP request was needed to identify this code-level issue.

Impact:
If exposed, the secret may allow attackers to forge session cookies.

OWASP Category:
A02 - Cryptographic Failures
CVSS Score: To be assessed
Severity: Pending assessment

Recommendation:
Store the secret securely using environment variables.

## Finding 2: Hardcoded Login Credentials

Evidence:
app.py contains hardcoded admin credentials.
Evidence type: Source-code review (app.py, line 18).
Observation: The application compares login inputs against fixed credentials in the source code.

Request: POST / with username=admin and password=demo123
Response: HTTP 302 Found; Location: /orders.

Impact:
Anyone who knows these credentials may access the admin portal.

OWASP Category:
A07 - Identification and Authentication Failures

CVSS Score: To be assessed
Severity: Pending assessment
Recommendation:
Use secure credential storage and password hashing.

## Finding 3: Missing Security Headers

Evidence:
Request: GET / (HTTP request to the local portal)
The HTTP response did not include:
- X-Frame-Options
- Content-Security-Policy
- X-Content-Type-Options
Response: HTTP 200 OK. The response did not include X-Frame-Options, Content-Security-Policy, or X-Content-Type-Options.

Impact:
Missing security headers may increase exposure to certain browser-based attacks.

OWASP Category:
A05 - Security Misconfiguration

CVSS Score: To be assessed
Severity: Pending assessment
Recommendation:
Configure appropriate HTTP security headers.

## Finding 4: Session Cookie Configuration

Evidence:
Request: POST / with valid demo login credentials
Session cookie inspection showed:
- Secure: False
- HttpOnly: True
- SameSite: Not specified
Response: HTTP 302 Found. Set-Cookie attributes: HttpOnly and Path=/. Secure and SameSite were not specified.

Impact:
Missing cookie attributes may weaken session protection.

OWASP Category:
A05 - Security Misconfiguration

CVSS Score: To be assessed
Severity: Pending assessment
Recommendation:
Enable Secure and SameSite attributes where appropriate.

## Finding 5: Potential Missing Order-Level Authorization

Evidence:
Authenticated admin session accessed sample order 102.
The reviewed route checks login status but does not visibly check order ownership.

Request 1: GET /order/101 (without authentication)
Response 1: HTTP 302 Found; Location: / (login page)

Request 2: GET /order/102 (with authenticated admin session)
Response 2: HTTP 200 OK; order details for customer Sara were displayed.

Impact:
If customers should only access their own orders, this may expose other customers' information.

OWASP Category:
A01 - Broken Access Control

CVSS Score: Not Scored - Requires authorization model confirmation
Severity: Unconfirmed
Recommendation:
Verify order ownership before displaying order details.

## Testing Limitations

- SQL injection was not confirmed.
- Invalid login handling returned a generic error.
  - Invalid password test: POST / with username=admin and password=wrong123 returned HTTP 200 with "Invalid username or password".
  - SQL injection probe: POST / with a quote character in the username returned HTTP 200; no SQL error was observed.
- Unauthenticated order access redirected to login.
- Order ownership issue requires confirmation of intended user permissions.
ires confirmation of intended user permissions.
- All testing was performed on the local isolated AquaFresh lab.
