"""Dev/sandbox auto-login helpers (see AutoLoginDevUserMiddleware)."""

from django.conf import settings
from django.http import HttpRequest, HttpResponse

SUPPRESS_DEV_AUTO_LOGIN_COOKIE = "asw_suppress_dev_auto_login"
SUPPRESS_DEV_AUTO_LOGIN_VALUE = "1"


def is_auto_login_enabled() -> bool:
    email = (getattr(settings, "AUTO_LOGIN_DEV_USER", "") or "").strip()
    if not email:
        return False
    return bool(settings.DEBUG or settings.SEED_DEV_USERS)


def is_auto_login_suppressed(request: HttpRequest) -> bool:
    return request.COOKIES.get(SUPPRESS_DEV_AUTO_LOGIN_COOKIE) == SUPPRESS_DEV_AUTO_LOGIN_VALUE


def _cookie_kwargs() -> dict[str, object]:
    return {
        "max_age": 60 * 60 * 24 * 30,
        "httponly": True,
        "samesite": "Lax",
        "secure": getattr(settings, "SESSION_COOKIE_SECURE", False),
    }


def set_suppress_cookie(response: HttpResponse) -> None:
    response.set_cookie(
        SUPPRESS_DEV_AUTO_LOGIN_COOKIE,
        SUPPRESS_DEV_AUTO_LOGIN_VALUE,
        **_cookie_kwargs(),
    )


def clear_suppress_cookie(response: HttpResponse) -> None:
    response.delete_cookie(SUPPRESS_DEV_AUTO_LOGIN_COOKIE, samesite="Lax")
