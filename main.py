import os
import pytz
import time
import smtplib

from datetime import datetime
from dotenv import load_dotenv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from iss import Iss
from sun_info import SunInfo
from location import Location
from ip_address import get_pubic_ip

DEFAULT_EMAIL_SUBJECT = "ISS Overhead Notifier"
EMAIL_BODY = "Look at the sky! The ISS is above you."

load_dotenv()


def send_email(_message):
    try:
        with smtplib.SMTP(os.getenv("HOST"), os.getenv("PORT")) as server:

            print("SMTP server connecting...")
            server.starttls()
            print("SMTP server connected")

            print("SMTP loging...")
            server.login(os.getenv("EMAIL"), os.getenv("PASSWORD"))
            print("SMTP login succeeded")

            print("Sending email...")

            server.send_message(_message)
            print(
                f'[{_message["From"]}] - email sent successfully to "{_message["To"]}".'
            )

    except smtplib.SMTPAuthenticationError as error:
        print(f"SMTP login failed: {error}")
    except smtplib.SMTPServerDisconnected as error:
        print(f"SMTP server disconnected unexpectedly: {error}")
    except Exception as error:
        print(f"An unexpected error occurred: {error}")


ip_address = get_pubic_ip()
current_location = Location(ip_address)

iss = Iss()

now = datetime.now(pytz.utc)
sun = SunInfo(current_location)

is_night = sun.is_night(now)

while is_night:
    now = datetime.now(pytz.utc)
    is_night = sun.is_night(now)

    is_iss_in_range = iss.is_in_range(current_location)

    print(
        f"Current location: {current_location.latitude}, {current_location.longitude}"
    )
    print(f"ISS location: {iss.latitude}, {iss.longitude}")

    print(f"Sunset: {sun.sunset}")
    print(f"Sunrise: {sun.sunrise}")

    print(f"Is night: {is_night}")
    print(f"In range: {is_iss_in_range}")

    if is_iss_in_range:

        message = MIMEMultipart()
        message["From"] = os.getenv("EMAIL")
        message["To"] = os.getenv("EMAIL")
        message["Subject"] = DEFAULT_EMAIL_SUBJECT
        message.attach(MIMEText(EMAIL_BODY, "plain"))

        send_email(message)

    time.sleep(60)
