from app.config.mail_config import conf
from fastapi_mail import FastMail, MessageSchema, MessageType
from rich import print

class NotificationService:

    def __init__(self):
        self.fm = FastMail(conf)

    async def send_email(self, data: dict, template_name: str):

        message = MessageSchema(
            subject=data.get("subject"),
            recipients=[data.get("email")],
            template_body=data.get("template_body"),
            subtype=MessageType.html
        )

        await self.fm.send_message(
            message,
            template_name=template_name
        )

        print(f"[bold green]Email sent to {data.get('email')} with subject '{data.get('subject')}'[/bold green]")

