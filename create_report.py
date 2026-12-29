import os
import glob
import re
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    PageBreak, Image
)

OUTPUT = "reports/AquaFresh_Final_Penetration_Testing_Report_UPDATED.pdf"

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
    fontSize=23,
    leading=30,
    textColor=colors.HexColor("#123B5D"),
    alignment=1,
    spaceAfter=18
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


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawString(45, 25, "AquaFresh Security Assessment")
    canvas.drawRightString(A4[0] - 45, 25, "Page %s" % doc.page)
    canvas.restoreState()


def para(text):
    story.append(Paragraph(text, styles["BodyText"]))
    story.append(Spacer(1, 7))


def heading(text):
    story.append(Paragraph(text, styles["Section"]))


def subheading(text):
    story.append(Paragraph(text, styles["SubSection"]))


def add_image(path):
    if os.path.exists(path):
        try:
            img = Image(path)
            img._restrictSize(6.2 * inch, 4.2 * inch)
            img.hAlign = "CENTER"
            story.append(img)
            story.append(Spacer(1, 10))
        except Exception:
            para("Image could not be added: " + escape(path))


# COVER PAGE

story.append(Spacer(1, 1.2 * inch))

story.append(Paragraph(
    "AQUAFRESH WATER DELIVERY",
    styles["CoverTitle"]
))

story.append(Paragraph(
    "FINAL PENETRATION TESTING REPORT",
    styles["CoverTitle"]
))

story.append(Spacer(1, 30))

para("<b>Prepared by:</b> Mehrab Zulfiqar")
para("<b>Organization:</b> EZITECH Software House (Pvt.) Ltd.")
para("<b>Assessment Date:</b> 29 December 2026")
para("<b>Project:</b> Cyber Security Internship")
para("<b>Environment:</b> Local Isolated Testing Lab")
para("<b>Assessment Type:</b> Web Application Security Assessment")

story.append(Spacer(1, 35))

para("<b>CONFIDENTIALITY NOTICE</b>")
para(
    "This report documents security testing performed against "
    "a sample AquaFresh application in an authorized local lab. "
    "It is intended for educational and assessment purposes."
)

story.append(PageBreak())


# PROJECT OVERVIEW

heading("1. Executive Summary")

para(
    "The AquaFresh Water Delivery project involved building and "
    "assessing a sample web application in an isolated lab environment. "
    "The assessment reviewed authentication, session management, "
    "HTTP security headers, order access controls and application code."
)

para(
    "Five security findings were documented. Remediation was "
    "implemented for several identified configuration and authentication "
    "issues. Retesting was performed where evidence was available."
)

para(
    "Some verification limitations remain and are documented "
    "in this report. CVSS scores are provisional or unassigned "
    "where sufficient evidence was unavailable."
)

heading("2. Project Overview")

para(
    "AquaFresh is a sample water delivery portal that allows users "
    "to log in, view orders and access order details. Generated sample "
    "customer data was used."
)

heading("3. Scope and Authorization")

for item in [
    "Only the local AquaFresh application was tested.",
    "No real customer information was used.",
    "No external websites or third-party systems were tested.",
    "Testing was performed in an isolated local lab.",
    "The application was accessed inside Kali Linux."
]:
    para("&bull; " + item)

heading("4. Lab Environment")

for item in [
    "Operating System: Kali Linux",
    "Virtualization: Oracle VirtualBox",
    "Containerization: Docker",
    "Application: Python Flask",
    "Web Server: Werkzeug Development Server",
    "Network: Internal Docker bridge network",
    "Tools: Git, GitHub, Firefox and HTTP inspection"
]:
    para("&bull; " + item)

heading("5. Testing Methodology")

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
    para("&bull; " + item)


# UPDATED FINDINGS

story.append(PageBreak())

heading("6. Updated Security Findings")

if os.path.exists("findings.md"):

    with open("findings.md", "r", encoding="utf-8") as file:
        lines = file.readlines()

    for line in lines:
        line = line.strip()

        if not line or line == "---":
            continue

        if line.startswith("# "):
            continue

        if line.startswith("## "):
            heading(escape(line[3:]))
            continue

        if line.startswith("### "):
            subheading(escape(line[4:]))
            continue

        if line.startswith("- "):
            content = escape(line[2:])
            content = re.sub(
                r"\*\*(.*?)\*\*", r"<b>\1</b>", content
            )
            para("&bull; " + content)
            continue

        content = escape(line)

        content = re.sub(
            r"\*\*(.*?)\*\*", r"<b>\1</b>", content
        )

        content = re.sub(
            r"`(.*?)`",
            r'<font name="Courier">\1</font>',
            content
        )

        para(content)

else:
    para("ERROR: findings.md was not found.")


# EVIDENCE SCREENSHOTS

story.append(PageBreak())

heading("7. Evidence and Screenshots")

para(
    "The following screenshots are included as supporting "
    "project evidence."
)

screenshots = sorted(glob.glob("*.png.jpeg"))

for path in screenshots:
    subheading(os.path.basename(path))
    add_image(path)

if os.path.exists("finding3-iframe-retest.png"):
    subheading("Finding 3: Iframe Retest Evidence")
    add_image("finding3-iframe-retest.png")


# BUILD PDF

doc.build(
    story,
    onFirstPage=footer,
    onLaterPages=footer
)

print("\nUPDATED PDF REPORT GENERATED SUCCESSFULLY!")
print("Location:", OUTPUT)
print("Screenshots included:", len(screenshots))
