from typing import Any

from allauth.account.models import EmailAddress
from allauth.account.signals import email_confirmed, user_signed_up
from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver
from django.http import HttpRequest

from apps.users.auto_login import is_auto_login_enabled
from apps.users.models import CustomUser
from apps.web.admin_notifications import notify_admins_new_user_signup


@receiver(user_signed_up)
def handle_sign_up(request: HttpRequest, user: CustomUser, **kwargs: Any) -> None:
    # customize this function to do custom logic on sign up, e.g. send a welcome email
    # or subscribe them to your mailing list.
    notify_admins_new_user_signup(user)


@receiver(user_logged_out)
def suppress_dev_auto_login_after_logout(sender: Any, request: HttpRequest, user: CustomUser, **kwargs: Any) -> None:
    if is_auto_login_enabled():
        request._set_auto_login_suppression = True


@receiver(user_logged_in)
def clear_dev_auto_login_suppression(sender: Any, request: HttpRequest, user: CustomUser, **kwargs: Any) -> None:
    if is_auto_login_enabled():
        request._clear_auto_login_suppression = True


@receiver(email_confirmed)
def update_user_email(sender: Any, request: HttpRequest, email_address: EmailAddress, **kwargs: Any) -> None:
    """
    When an email address is confirmed make it the primary email.
    """
    # This also sets user.email to the new email address.
    # hat tip: https://stackoverflow.com/a/29661871/8207
    email_address.set_as_primary()
