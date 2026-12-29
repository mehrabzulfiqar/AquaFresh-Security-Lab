# AquaFresh Security Assessment - Findings

## Finding 1: Hardcoded Secret Key

**Evidence:**

`app.py` loads the Flask secret key from the `AQUAFRESH_SECRET_KEY` environment variable.

**Evidence type:** Source-code review (`app.py`).

**Observation:** A fixed secret key is assigned directly in the application code. No HTTP request was needed to identify this code-level issue.

**Impact:**
The original hardcoded Flask secret key could allow an attacker with access to the exposed key to forge session cookies. The issue was remediated by loading the secret key from the `AQUAFRESH_SECRET_KEY` environment variable. The application now refuses to start if the variable is missing.

**Remediation Status:** Fixed. Environment-based configuration implemented.

**OWASP Category:** A02 – Cryptographic Failures

**CVSS v3.1:** Not scored

**Reason:** The original secret key exposure was identified through source-code review. The remediation was verified, but exploitation was not independently retested.

**Status:** Fixed and configuration verified.

**Recommendation:**

Store the secret securely using environment variables. Do not publish the secret key in a public repository, and rotate it if exposed.

---

## Finding 2: Hardcoded Login Credentials

**Evidence:**

**Evidence:**

The original application contained hardcoded admin credentials.

**Evidence type:** Source-code review of the original application (`app.py`).

**Observation:** The application compares login inputs against fixed credentials in the source code.

**Request:** POST / with the original demo credentials (password redacted).
**Response:** HTTP 302 Found; Location: /orders.

**Impact:**
The original hardcoded admin credentials could allow unauthorized users to access the administrative orders page. The issue was remediated by moving the admin username and password hash into environment variables. Password verification is performed using `check_password_hash()`.

**Remediation Status:** Fixed. Environment-based credentials and password-hash verification implemented.
**OWASP Category:** A07 – Identification and Authentication Failures

**CVSS v3.1:** Not scored

**Reason:** The original hardcoded credentials were identified through source-code review. The remediation was verified in the application code, but independent post-fix authentication retest evidence was not recorded.

**Status:** Fixed in code. Environment-based credentials and password-hash verification implemented.
**Severity:** Not assessed – CVSS not scored.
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
The original application did not include important browser security headers. This could increase exposure to risks such as MIME-type sniffing and clickjacking. The issue was addressed by adding X-Content-Type-Options, X-Frame-Options, and Content-Security-Policy headers.

**Remediation Status:** Fixed and retested. The application returned HTTP 200 with all three security headers present.
**Additional Test – Iframe Embedding:**

**Original Result:** Login page displayed inside the iframe before security headers were applied.

**Retest Result:** BLOCKED – Firefox prevented the login page from being embedded in an iframe.

**Evidence:** X-Frame-Options: DENY and Content-Security-Policy: frame-ancestors 'none'.

**Retest Screenshot:** `finding3-iframe-retest.png`

**Remediation Status:** Fixed and retested. All three security headers were present in the current application response.


**OWASP Category:** A05 – Security Misconfiguration

**CVSS v3.1:** Not scored

**Reason:** Missing security headers were identified, but no exploitable security impact was demonstrated.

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
**After Remediation / Retest:**

HTTP Status: 200
Final page: /orders
Session cookie attributes:
- HttpOnly: True
- SameSite: Lax
- Secure: False (local HTTP lab; production should use HTTPS)

Retest evidence: `evidence-finding4-after.txt`

**Impact:**
The absence of the Secure attribute means the session cookie may be transmitted over unencrypted HTTP connections, exposing it to interception on an insecure network. The SameSite attribute is also not explicitly configured, which may increase CSRF risk depending on browser defaults and application behavior. The HttpOnly attribute is enabled, which helps protect the cookie from JavaScript access.

**OWASP Category:** A05 – Security Misconfiguration

**CVSS v3.1:** Not scored
**Reason:** Secure cookie transmission could not be assessed under the local HTTP-only lab environment.
**Status:** Partially fixed and retested

**Recommendation:**
Enable the Secure attribute when deploying over HTTPS and configure an appropriate SameSite policy, such as Lax. Keep HttpOnly enabled.

---

## Finding 5: Missing Order-Level Authorization Check

**Evidence:**

After successfully logging in with the demo admin account, the following requests were tested:

| Request | Response | Customer displayed |
|---|---|---|
| GET /order/101 | HTTP 200 OK | Ali |
| GET /order/102 | HTTP 200 OK | Sara |
| GET /order/103 | HTTP 200 OK | Ahmed |

All three order detail pages were accessible through the same authenticated admin account.

**Additional Evidence – Source-Code Review:**

The `/order/<int:order_id>` route checks whether a user is logged in but does not verify order ownership.

**Testing Limitation:**
Only the admin account was available. Customer-level access and cross-customer authorization were not tested. Therefore, unauthorized customer access remains unconfirmed.

**Impact:**

The application does not currently demonstrate customer-level ownership enforcement. Unauthorized customer access has not been confirmed.

**OWASP Category:** A01 – Broken Access Control

**CVSS Score:** Not scored – further verification required.

**Severity:** Unconfirmed.

**Recommendation:**

Implement customer-specific authentication and verify that each requested order belongs to the authenticated customer before displaying its details.

---

## Testing Limitations

- SQL injection was not confirmed.
- Invalid login handling returned a generic error.
  - Invalid password test: POST / with username=admin and password=wrong123 returned HTTP 200 with "Invalid username or password".
  - SQL injection probe: POST / with a quote character in the username returned HTTP 200; no SQL error was observed.
- Unauthenticated order access redirected to login.
- Customer-level cross-customer access was not demonstrated because separate customer accounts were unavailable.
- All testing was performed on the local isolated AquaFresh lab.
