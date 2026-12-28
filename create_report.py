import os
import glob
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table,
    TableStyle, PageBreak, Image
)

OUTPUT = "reports/AquaFresh_Final_Penetration_Testing_Report.pdf"

os.makedirs("reports", exist_ok=True)

doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=A4,
    rightMargin=45,
    leftMargin=45,
    topMargin=55,
    bottomMargin=45
)

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="CoverTitle",
    parent=styles["Title"],
    fontSize=25,
    leading=32,
    textColor=colors.HexColor("#123B5D"),
    alignment=1,
    spaceAfter=20
))

styles.add(ParagraphStyle(
    name="Section",
    parent=styles["Heading1"],
    fontSize=16,
    textColor=colors.HexColor("#145374"),
    spaceBefore=15,
    spaceAfter=10
))

styles.add(ParagraphStyle(
    name="SubSection",
    parent=styles["Heading2"],
    textColor=colors.HexColor("#2878A5"),
    spaceBefore=10,
    spaceAfter=6
))

story = []

def heading(text):
    story.append(Paragraph(text, styles["Section"]))

def subheading(text):
    story.append(Paragraph(text, styles["SubSection"]))

def para(text):
    story.append(Paragraph(text, styles["BodyText"]))
    story.append(Spacer(1, 7))

def bullet(text):
    para("&bull; " + text)

def add_table(data, widths=None):
    table = Table(data, colWidths=widths, repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#145374")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#EAF3F8")])
    ]))
    story.append(table)
    story.append(Spacer(1, 12))

def add_image(path):
    if os.path.exists(path):
        try:
            img = Image(path, width=6.2*inch, height=4.2*inch)
            img.hAlign = "CENTER"
            img._restrictSize(6.2*inch, 4.2*inch)
            story.append(img)
            story.append(Spacer(1, 8))
        except Exception as e:
            para("Image could not be added: " + path)

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawString(45, 25, "AquaFresh Security Assessment")
    canvas.drawRightString(
        A4[0] - 45, 25, "Page %s" % doc.page
    )
    canvas.restoreState()


# COVER PAGE

story.append(Spacer(1, 1.2*inch))

story.append(Paragraph(
    "AQUAFRESH WATER DELIVERY",
    styles["CoverTitle"]
))

story.append(Paragraph(
    "FINAL PENETRATION TESTING REPORT",
    styles["CoverTitle"]
))

story.append(Spacer(1, 25))

para("<b>Prepared by:</b> Mehrab Zulfiqar")
para("<b>Organization:</b> EZITECH Software House (Pvt.) Ltd.")
para("<b>Assessment Date:</b> 28 December 2026")
para("<b>Project:</b> Cyber Security Internship")
para("<b>Environment:</b> Local Isolated Testing Lab")
para("<b>Assessment Type:</b> Web Application Security Assessment")

story.append(Spacer(1, 1*inch))

para("<b>CONFIDENTIALITY NOTICE</b>")
para(
    "This report documents security testing performed against "
    "a sample AquaFresh application in an authorized local lab. "
    "It is intended for educational and assessment purposes."
)

story.append(PageBreak())


# EXECUTIVE SUMMARY

heading("1. Executive Summary")

para(
    "The AquaFresh Water Delivery project involved building and "
    "assessing a sample web application in an isolated lab environment. "
    "The assessment reviewed authentication, session management, "
    "HTTP security headers, order access controls and application code."
)

para(
    "Five security observations were documented. Remediation was "
    "implemented for the identified configuration and authentication "
    "issues. Retesting confirmed the presence of the configured security "
    "headers and improvements to session cookie attributes."
)

para(
    "Some verification limitations remain. In particular, independent "
    "post-fix authentication testing was not fully documented, the Secure "
    "cookie attribute remains False in the local HTTP environment, and "
    "customer-level order authorization could not be verified."
)

heading("2. Project Overview")

para(
    "AquaFresh is a sample water delivery portal that allows users "
    "to log in, view orders and access order details. Generated sample "
    "customer data was used."
)

heading("3. Scope and Authorization")

bullet("Only the local AquaFresh application was tested.")
bullet("No real customer information was used.")
bullet("No external websites or third-party systems were tested.")
bullet("Testing was performed in an isolated Docker lab.")
bullet("The application was accessed inside Kali Linux.")

para(
    "<b>Portal:</b> http://172.18.0.2:5000 "
    "(private internal lab address)"
)

heading("4. Lab Environment and Architecture")

add_table([
    ["Component", "Description"],
    ["Operating System", "Kali Linux"],
    ["Virtualization", "Oracle VirtualBox"],
    ["Containerization", "Docker"],
    ["Application", "Python Flask"],
    ["Web Server", "Werkzeug Development Server"],
    ["Network", "Internal Docker bridge network"],
    ["Network Name", "aquafresh-net"],
    ["Container IP", "172.18.0.2"]
])

para(
    "A VirtualBox snapshot named AquaFresh-Lab-Before-Testing "
    "was created before security testing."
)

heading("5. Technologies and Tools")

for item in [
    "Kali Linux",
    "Docker",
    "Python and Flask",
    "Git and GitHub",
    "Firefox",
    "HTTP request and response inspection",
    "Source-code review",
    "VirtualBox"
]:
    bullet(item)

heading("6. Reconnaissance")

add_table([
    ["Page", "Endpoint", "Purpose"],
    ["/", "Login", "User authentication"],
    ["/orders", "Orders", "View orders"],
    ["/order/<id>", "Order Details", "Individual order information"],
    ["/logout", "Logout", "Clear session"]
])

para(
    "The application uses session-based authentication. "
    "The order ID is supplied through the URL. "
    "No search input was identified on the orders page."
)

heading("7. Testing Methodology")

for item in [
    "Application navigation and functionality review",
    "Source-code security review",
    "Authentication testing",
    "HTTP security header inspection",
    "Session cookie attribute inspection",
    "Order access-control review",
    "Network isolation verification",
    "Remediation verification and retesting"
]:
    bullet(item)


# FINDINGS

story.append(PageBreak())

heading("8. Security Findings")

subheading("Finding 1: Hardcoded Flask Secret Key")

para("<b>OWASP:</b> A02 - Cryptographic Failures")
para("<b>Original Observation:</b> A fixed Flask secret key was assigned directly in application code.")
para(
    "<b>Impact:</b> Exposure of the secret key could allow session "
    "cookie forgery."
)
para(
    "<b>Remediation:</b> The application was changed to load the "
    "secret key from the AQUAFRESH_SECRET_KEY environment variable. "
    "The application refuses to start if the variable is missing."
)
para("<b>Status:</b> Fixed; configuration verified.")
para(
    "<b>CVSS v3.1:</b> Not scored. Independent exploitation and "
    "post-fix retesting were not documented."
)

subheading("Finding 2: Hardcoded Admin Login Credentials")

para("<b>OWASP:</b> A07 - Identification and Authentication Failures")
para(
    "<b>Original Observation:</b> Admin credentials were stored "
    "directly in the original application source code."
)
para(
    "<b>Evidence:</b> Original demo login returned HTTP 302 Found "
    "and redirected to /orders."
)
para(
    "<b>Remediation:</b> Admin username and password hash were moved "
    "to environment variables. Password verification uses "
    "check_password_hash()."
)
para("<b>Status:</b> Fixed in code; independent post-fix authentication retest not documented.")
para("<b>CVSS v3.1:</b> Not scored.")

subheading("Finding 3: Missing Security Headers")

para("<b>OWASP:</b> A05 - Security Misconfiguration")
para(
    "<b>Original Observation:</b> The original HTTP response did not "
    "include X-Frame-Options, Content-Security-Policy and "
    "X-Content-Type-Options."
)
para(
    "<b>Remediation:</b> All three security headers were configured."
)
para(
    "<b>Retest:</b> HTTP 200 OK. The response included "
    "X-Content-Type-Options: nosniff, X-Frame-Options: DENY and "
    "Content-Security-Policy with frame-ancestors 'none'."
)
para(
    "<b>Additional Observation:</b> The recorded iframe test showed "
    "the login page displayed inside an iframe. This result should be "
    "retested in the browser after remediation to resolve the discrepancy."
)
para("<b>Status:</b> Headers fixed and retested; iframe behavior requires verification.")
para("<b>CVSS v3.1:</b> Not scored.")

subheading("Finding 4: Session Cookie Configuration")

para("<b>OWASP:</b> A05 - Security Misconfiguration")
para(
    "<b>Original Observation:</b> The session cookie did not specify "
    "Secure or SameSite attributes."
)
para(
    "<b>Retest:</b> HttpOnly=True, SameSite=Lax and Secure=False."
)
para(
    "<b>Impact:</b> Without Secure, cookies may be transmitted over "
    "unencrypted HTTP connections."
)
para(
    "<b>Remediation:</b> SameSite=Lax and HttpOnly were enabled. "
    "Secure should be enabled when deploying over HTTPS."
)
para(
    "<b>Status:</b> Partially fixed and retested. Secure=False remains "
    "in the local HTTP lab."
)
para("<b>CVSS v3.1:</b> Not scored.")

subheading("Finding 5: Missing Order-Level Authorization Check")

para("<b>OWASP:</b> A01 - Broken Access Control")
para(
    "<b>Observation:</b> The order detail route checks login status "
    "but does not verify order ownership."
)
add_table([
    ["Request", "Response", "Customer"],
    ["GET /order/101", "HTTP 200", "Ali"],
    ["GET /order/102", "HTTP 200", "Sara"],
    ["GET /order/103", "HTTP 200", "Ahmed"]
])
para(
    "<b>Limitation:</b> Testing used only the admin account. "
    "Separate customer accounts were unavailable. Unauthorized "
    "cross-customer access was therefore not confirmed."
)
para(
    "<b>Recommendation:</b> Implement customer-specific authentication "
    "and verify that each order belongs to the authenticated customer."
)
para("<b>Status:</b> Further verification required.")
para("<b>CVSS v3.1:</b> Not scored; severity unconfirmed.")


# CVSS

heading("9. CVSS v3.1 Assessment")

para(
    "CVSS scoring was not assigned to the five observations because "
    "the available evidence did not support a sufficiently verified "
    "severity assessment for each issue. No numeric scores or severity "
    "ratings have been invented."
)

add_table([
    ["Finding", "CVSS Score", "Assessment"],
    ["1. Secret Key", "Not Scored", "Configuration verified"],
    ["2. Login Credentials", "Not Scored", "Post-fix retest missing"],
    ["3. Security Headers", "Not Scored", "Headers retested"],
    ["4. Session Cookie", "Not Scored", "Partially fixed"],
    ["5. Order Authorization", "Not Scored", "Unconfirmed"]
])


# REMEDIATION

heading("10. Remediation Summary")

add_table([
    ["Finding", "Remediation"],
    ["1", "Environment-based secret key"],
    ["2", "Environment-based credentials and password hashing"],
    ["3", "Security response headers"],
    ["4", "HttpOnly and SameSite cookie attributes"],
    ["5", "Customer-specific order ownership verification"]
])

heading("11. Retesting Results")

para(
    "Finding 3: All three configured security headers were present "
    "in the recorded HTTP response."
)
para(
    "Finding 4: HttpOnly and SameSite=Lax were present. Secure "
    "remains False in the local HTTP environment."
)
para(
    "Finding 5: All three sample orders returned HTTP 200 under "
    "the admin account. Customer-level access was not tested."
)
para(
    "Finding 1: Environment-variable configuration was verified."
)
para(
    "Finding 2: Environment-based credentials and password-hash "
    "verification were implemented. Independent post-fix login "
    "testing was not documented."
)

heading("12. Testing Limitations")

for item in [
    "SQL injection was not confirmed.",
    "Invalid login returned a generic error message.",
    "Unauthenticated order access redirected to login.",
    "Customer-level cross-customer authorization was not tested.",
    "The Secure cookie attribute was not verified over HTTPS.",
    "No external systems were tested.",
    "Some post-fix tests were not independently documented."
]:
    bullet(item)

heading("13. Conclusion")

para(
    "The AquaFresh project successfully established a local isolated "
    "web application testing environment and documented five security "
    "observations. Remediation improved application configuration, "
    "authentication handling, response headers and session cookie "
    "settings."
)

para(
    "Further verification is recommended for customer-level order "
    "authorization, HTTPS cookie security, iframe behavior after "
    "remediation and post-fix authentication."
)

para(
    "All activities were conducted within the authorized local lab "
    "environment for educational cybersecurity assessment."
)


# APPENDIX: SCREENSHOTS

story.append(PageBreak())
heading("14. Evidence and Screenshots")

para(
    "The following screenshots are included as supporting project "
    "evidence. Original filenames are retained for identification."
)

screenshots = sorted(glob.glob("*.png.jpeg"))

for path in screenshots:
    story.append(Paragraph(
        os.path.basename(path),
        styles["Heading3"]
    ))
    add_image(path)

if os.path.exists("finding3-iframe-test.png"):
    story.append(Paragraph(
        "Additional Evidence: Finding 3 Iframe Test",
        styles["Heading3"]
    ))
    add_image("finding3-iframe-test.png")


# BUILD PDF

doc.build(
    story,
    onFirstPage=footer,
    onLaterPages=footer
)

print("\nPDF REPORT GENERATED SUCCESSFULLY!")
print("Location:", OUTPUT)
print("Screenshots included:", len(screenshots))
