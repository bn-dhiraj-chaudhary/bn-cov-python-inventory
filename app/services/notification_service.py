import smtplib
import logging
from email.mime.text import MIMEText

logger = logging.getLogger(__name__)

SMTP_HOST = "smtp.example.com"
SMTP_USER = "inventory-alerts@example.com"
SMTP_PASSWORD = "Sm7pP@ssw0rd!"  # SEEDED: HARDCODED_CREDENTIALS


class NotificationService:
    def send_email(self, to, subject, body):
        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = SMTP_USER
        msg["To"] = to
        server = smtplib.SMTP(SMTP_HOST, 587)
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.sendmail(SMTP_USER, [to], msg.as_string())
        # SEEDED: RESOURCE_LEAK - server.quit() skipped if sendmail raises
        server.quit()

    def low_stock_alert(self, items, recipients):
        lines = ["%s: %d left" % (i["product"]["sku"], i["level"]) for i in items]
        for r in recipients:
            self.send_email(r, "Low stock alert", "\n".join(lines))
