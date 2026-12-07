import os
import smtplib
import ssl

from pathlib import Path
from dotenv import load_dotenv


# Load project .env
ENV_PATH = Path(__file__).resolve().parent / ".env"
load_dotenv(ENV_PATH, override=True)

username = os.getenv("MAIL_USERNAME")
password = os.getenv("MAIL_PASSWORD", "").replace(" ", "").strip()

print("Username loaded:", bool(username))
print("Password loaded:", bool(password))
print("Password length:", len(password))


try:
    context = ssl.create_default_context()

    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as server:

        print("1. Connecting to Gmail...")
        server.ehlo()

        print("2. Starting TLS...")
        server.starttls(context=context)

        server.ehlo()

        print("3. Authenticating...")

        server.login(username, password)

        print("4. Gmail authentication successful!")

except Exception as e:
    print(f"Failed: {type(e).__name__}: {e}")