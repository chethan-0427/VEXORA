import os
import smtplib
from email.message import EmailMessage

def send_submission():
    smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    smtp_email = os.getenv("SMTP_EMAIL", "ffchethan27@gmail.com")
    smtp_password = os.getenv("SMTP_PASSWORD", "zzde kjwo ofie hioy")

    recipient = "operations@elytespark.com"
    subject = "Internship Project Submission – VEXORA Smart E-Commerce & Inventory Management System"

    body = """Dear ElyteSpark Team,

I am submitting my internship project, VEXORA – Smart E-Commerce & Inventory Management System, for your review and evaluation.

As per the submission guidelines, I have included the following deliverables:
- Complete project source code.
- Project documentation and final report.
- Application output screenshots and results.
- Explanation of the implementation, architecture and technologies used.

The project is developed using React, Flask, Python, SQLAlchemy and PostgreSQL, with deployment on Render. The payment gateway integration is configured in Cashfree Sandbox mode for testing purposes.

Please find the attached project deliverables for your review.

Kindly acknowledge receipt of my submission and let me know if any additional information is required.

Thank you.

Regards,
Chethan S
USN: 1MJ24CD012
MVJ College of Engineering"""

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = smtp_email
    msg["To"] = recipient
    msg.set_content(body)

    report_dir = os.path.abspath(os.path.dirname(__file__))

    attachments = [
        ("VEXORA_Final_Project_Report.pdf", os.path.join(report_dir, "VEXORA_Final_Project_Report.pdf"), "application", "pdf"),
        ("VEXORA_Final_Project_Report.docx", os.path.join(report_dir, "VEXORA_Final_Project_Report.docx"), "application", "vnd.openxmlformats-officedocument.wordprocessingml.document"),
        ("VEXORA_Source_Code.zip", os.path.join(report_dir, "VEXORA_Source_Code.zip"), "application", "zip"),
        ("VEXORA_Screenshots_and_Results.zip", os.path.join(report_dir, "VEXORA_Screenshots_and_Results.zip"), "application", "zip")
    ]

    for filename, path, maintype, subtype in attachments:
        with open(path, "rb") as f:
            data = f.read()
            msg.add_attachment(data, maintype=maintype, subtype=subtype, filename=filename)

    print(f"Connecting to {smtp_host}:{smtp_port}...")
    with smtplib.SMTP(smtp_host, smtp_port) as server:
        server.starttls()
        server.login(smtp_email, smtp_password)
        server.send_message(msg)

    print("[SUCCESS] Email sent successfully to operations@elytespark.com!")

if __name__ == "__main__":
    send_submission()
