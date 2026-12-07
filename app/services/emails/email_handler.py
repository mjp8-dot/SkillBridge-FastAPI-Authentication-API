from app.services.emails.notificationService import NotificationService


class EmailHandler:

    def __init__(self):
        self.notification_service = NotificationService()

    async def send_signup_email(self, username, user_email):

        data = {
            "email": user_email,
            "subject": "Welcome to SkillBridge",
            "template_body": {
                "username": username,
                "email": user_email
            }
        }

        await self.notification_service.send_email(
            data,
            template_name="signup.html"
        )

    async def send_login_email(self, username, user_email, login_time):

        data = {
            "email": user_email,
            "subject": "Login Notification",
            "template_body": {
                "username": username,
                "email": user_email,
                "login_time": login_time
            }
        }

        await self.notification_service.send_email(
            data,
            template_name="login.html"
        )

    async def send_update_profile_email(self, username, user_email, updated_fields: dict):

        data = {
            "email": user_email,
            "subject": "Profile Update Notification",
            "template_body": {
                "username": username,
                "email": user_email,
                "updated_fields": updated_fields
            }
        }

        await self.notification_service.send_email(
            data,
            template_name="update.html"
        )