from typing import TYPE_CHECKING, cast

from allauth.account import app_settings
from allauth.account.models import EmailAddress
from django.conf import settings
from django.http import HttpRequest

if TYPE_CHECKING:
    from apps.users.models import CustomUser


def require_email_confirmation() -> bool:
    return settings.ACCOUNT_EMAIL_VERIFICATION == app_settings.EmailVerificationMethod.MANDATORY


def user_has_confirmed_email_address(user: CustomUser, email: str) -> bool:
    try:
        email_obj = EmailAddress.objects.get_for_user(user, email)
        return email_obj.verified
    except EmailAddress.DoesNotExist:
        return False


def get_authenticated_user(request: HttpRequest) -> CustomUser:
    """
    Get the authenticated user, resolving API-key auth if needed.

    Callers must guarantee authentication (e.g. via permission classes or login_required).
    """
    if request.user.is_anonymous:
        raise ValueError("get_authenticated_user requires an authenticated user")
    else:
        return cast("CustomUser", request.user)
