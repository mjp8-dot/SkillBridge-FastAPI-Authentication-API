import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi_mail import ConnectionConfig


# Project directories
BASE_DIR = Path(__file__).resolve().parents[1]
PROJECT_ROOT = BASE_DIR.parent

# Load environment variables
load_dotenv(PROJECT_ROOT / ".env")


conf = ConnectionConfig(
    MAIL_USERNAME=os.getenv("MAIL_USERNAME"),
    MAIL_PASSWORD=os.getenv("MAIL_PASSWORD", "").replace(" ", "").strip(),
    MAIL_FROM=os.getenv("MAIL_FROM"),

    MAIL_PORT=587,
    MAIL_SERVER="smtp.gmail.com",

    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,

    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True,

    TEMPLATE_FOLDER=BASE_DIR / "templates"
)

print("MAIL CONFIG CHECK")
print("Username:", conf.MAIL_USERNAME)
print("Sender:", conf.MAIL_FROM)
print("Password loaded:", bool(conf.MAIL_PASSWORD))
print("Password length:", len(conf.MAIL_PASSWORD))
print("SMTP server:", conf.MAIL_SERVER)
print("SMTP port:", conf.MAIL_PORT)
print("STARTTLS:", conf.MAIL_STARTTLS)
print("SSL/TLS:", conf.MAIL_SSL_TLS)