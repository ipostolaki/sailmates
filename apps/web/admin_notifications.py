from __future__ import annotations

from django.core.mail import mail_admins

from apps.users.models import CustomUser


def notify_admins_new_user_signup(user: CustomUser) -> None:
    mail_admins(
        "New user signup for Sailmates!",
        f"A new user signed up.\n\nEmail: {user.email}",
        fail_silently=True,
    )
