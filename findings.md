# AquaFresh Security Assessment - Findings

## Finding 1: Hardcoded Secret Key

**Evidence:**

`app.py` line 4 contains a hardcoded Flask secret key.

**Evidence type:** Source-code review (`app.py`, line 4).

**Observation:** A fixed secret key is assigned directly in the application code. No HTTP request was needed to identify this code-level issue.

**Impact:**
The Flask secret key is hardcoded in app.py, which is available in the public GitHub repository. Anyone who can access the public repository can read the key. With this key, an attacker can create a valid signed session cookie containing an arbitrary username. Because the application trusts the signed session data, the attacker can impersonate that user and access protected pages.

**OWASP Category:** A02 – Cryptographic Failures

**CVSS Score:** To be assessed

**Severity:** Pending assessment

**Recommendation:**

Store the secret securely using environment variables. Do not publish the secret key in a public repository, and rotate it if exposed.

---

## Finding 2: Hardcoded Login Credentials

**Evidence:**
app.py contains hardcoded admin credentials.

**Evidence type:** Source-code review (app.py, line 18).

**Observation:** The application compares login inputs against fixed credentials in the source code.

**Request:** POST / with username=admin and password=demo123

**Response:** HTTP 302 Found; Location: /orders.

**Impact:**
An attacker who knows these credentials can log in as admin and see every customer's orders.

**OWASP Category:** A07 – Identification and Authentication Failures

**CVSS Score:** To be assessed

**Severity:** Pending assessment

**Recommendation:**
Use secure credential storage and password hashing.

---

## Finding 3: Missing Security Headers

**Evidence:**
**Request:** GET / (local AquaFresh portal)

**Response:** HTTP 200 OK.

Actual response headers inspected:

```text
Server: Werkzeug/3.1.9 Python/3.11.18
Content-Type: text/html; charset=utf-8
Content-Length: 1198
Connection: close
```

The response did not include the following security headers:

- X-Frame-Options
- Content-Security-Policy
- X-Content-Type-Options
**Impact:**
The login page can be loaded inside an iframe hosted on another page. This means an attacker could embed the genuine login page within a deceptive page and attempt to trick a user into interacting with it and entering their credentials without realizing the page is embedded. This creates a potential clickjacking risk.
**Additional Test – Iframe Embedding:**

**Result:** Successful – login page displayed inside the iframe.

**Screenshot:** `finding3-iframe-test.png`

Actual clickjacking exploitation was not performed.

**OWASP Category:** A05 – Security Misconfiguration

**CVSS Score:** To be assessed

**Severity:** Pending assessment

**Recommendation:**

Configure X-Frame-Options or CSP frame-ancestors, X-Content-Type-Options: nosniff, and an appropriate Content-Security-Policy.

---

## Finding 4: Session Cookie Configuration

**Evidence:**
**Request:** POST / with valid demo login credentials
Session cookie inspection showed:
- Secure: False
- HttpOnly: True
- SameSite: Not specified
**Response:**  HTTP 302 Found. Set-Cookie attributes: HttpOnly and Path=/. Secure and SameSite were not specified.

**Impact:**
The absence of the Secure attribute means the session cookie may be transmitted over unencrypted HTTP connections, exposing it to interception on an insecure network. The SameSite attribute is also not explicitly configured, which may increase CSRF risk depending on browser defaults and application behavior. The HttpOnly attribute is enabled, which helps protect the cookie from JavaScript access.

**OWASP Category:** A05 – Security Misconfiguration

**CVSS Score:** To be assessed

**Severity:** Pending assessment

**Recommendation:**
Enable the Secure attribute when deploying over HTTPS and configure an appropriate SameSite policy, such as Lax. Keep HttpOnly enabled.

---

## Finding 5: Missing Order-Level Authorization Check

**Evidence:**

After successfully logging in with the demo admin account, the following requests were made using the authenticated session:

| Request | Response | Customer displayed |
|---|---|---|
| GET /order/101 | HTTP 200 OK | Ali |
| GET /order/102 | HTTP 200 OK | Sara |
| GET /order/103 | HTTP 200 OK | Ahmed |

The responses show that all three order detail pages were accessible through the same authenticated admin session.

**Additional Evidence – Source-Code Review:**

The `/order/<int:order_id>` route checks whether a user is logged in but does not verify whether the requested order belongs to that user.

**Impact:**

The route does not enforce order ownership. Based on the source-code review, a customer account accessing this route could potentially view another customer's order by changing the order number in the URL. This behavior was not independently verified using separate customer accounts.

**OWASP Category:** A01 – Broken Access Control

**CVSS Score:** Not scored – customer-level access requires further verification.

**Severity:** Pending confirmation.

**Recommendation:**

Verify that the requested order belongs to the authenticated customer before displaying its details.

**Testing Limitation:**

The current lab provides a demo admin account but no separate customer accounts. Therefore, customer-level cross-customer access was not independently demonstrated.
---

## Testing Limitations

- SQL injection was not confirmed.
- Invalid login handling returned a generic error.
  - Invalid password test: POST / with username=admin and password=wrong123 returned HTTP 200 with "Invalid username or password".
  - SQL injection probe: POST / with a quote character in the username returned HTTP 200; no SQL error was observed.
- Unauthenticated order access redirected to login.
- Customer-level cross-customer access was not demonstrated because separate customer accounts were unavailable.
- All testing was performed on the local isolated AquaFresh lab.
