from collections.abc import Callable

from django.conf import settings
from django.contrib.auth import login
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect
from django.urls import reverse

from apps.users.auto_login import (
    clear_suppress_cookie,
    is_auto_login_suppressed,
    set_suppress_cookie,
)
from apps.users.models import CustomUser


class AutoLoginDevUserMiddleware:
    """
    Sign in unauthenticated requests as AUTO_LOGIN_DEV_USER when seeding is allowed.

    Gated the same way as bootstrap_dev_users (DEBUG or SEED_DEV_USERS) so production
    never auto-authenticates. Intended for cloud-agent / sandbox browsers.

    After an intentional logout, a browser cookie suppresses auto-login until the user
    signs in again or visits the dev "auto-login again" control.
    """

    def __init__(self, get_response: Callable[[HttpRequest], HttpResponse]) -> None:
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        email = (getattr(settings, "AUTO_LOGIN_DEV_USER", "") or "").strip()
        if (
            email
            and not request.user.is_authenticated
            and (settings.DEBUG or settings.SEED_DEV_USERS)
            and not is_auto_login_suppressed(request)
        ):
            user = CustomUser.objects.filter(email__iexact=email).first()
            if user is not None:
                login(request, user, backend="django.contrib.auth.backends.ModelBackend")

        response = self.get_response(request)

        if getattr(request, "_set_auto_login_suppression", False):
            set_suppress_cookie(response)
        elif getattr(request, "_clear_auto_login_suppression", False):
            clear_suppress_cookie(response)

        return response


class RedirectAuthenticatedSignupMiddleware:
    """Send logged-in users away from the signup page."""

    def __init__(self, get_response: Callable[[HttpRequest], HttpResponse]) -> None:
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        signup_path = reverse("account_signup")
        if (
            request.user.is_authenticated
            and request.method == "GET"
            and request.path.rstrip("/") == signup_path.rstrip("/")
        ):
            return redirect(reverse("web:home"))
        return self.get_response(request)
