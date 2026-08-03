from email.message import EmailMessage
import aiosmtplib

from jinja2 import Environment
from jinja2 import FileSystemLoader

from app.core.config import settings
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

env = Environment(
    loader=FileSystemLoader(BASE_DIR / "templates")
)

class EmailService:

    @staticmethod
    async def send_otp_email(
        email: str,
        name: str,
        otp: str,
    ):

        template = env.get_template("otp_email.html")

        html = template.render(
            name=name,
            otp=otp,
        )

        message = EmailMessage()

        message["From"] = settings.EMAIL_FROM
        message["To"] = email
        message["Subject"] = "Verify your Email"

        message.set_content(
            f"Your OTP is {otp}"
        )

        message.add_alternative(
            html,
            subtype="html",
        )

        try:
            await aiosmtplib.send(
                message,
                hostname=settings.EMAIL_HOST,
                port=settings.EMAIL_PORT,
                username=settings.EMAIL_ADDRESS,
                password=settings.EMAIL_PASSWORD,
                start_tls=True,
                timeout=20,
            )

        except Exception as e:
            raise ValueError(f"Unable to send email: {str(e)}")