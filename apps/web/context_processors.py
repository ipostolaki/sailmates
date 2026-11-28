from copy import copy
from typing import Any

from django.conf import settings
from django.http import HttpRequest

from apps.users.auto_login import is_auto_login_enabled, is_auto_login_suppressed

from .meta import absolute_url, get_server_root
from .version import get_app_version


def project_meta(request: HttpRequest) -> dict[str, Any]:
    # modify these values as needed and add whatever else you want globally available here
    project_data = copy(settings.PROJECT_METADATA)
    project_data["TITLE"] = "{} | {}".format(project_data["NAME"], project_data["DESCRIPTION"])
    return {
        "project_meta": project_data,
        "server_url": get_server_root(),
        "page_url": absolute_url(request.path),
        "page_title": "",
        "page_description": "",
        "page_image": "",
        "turnstile_key": getattr(settings, "TURNSTILE_KEY", None),
        "app_version": get_app_version(),
    }


def csrf_settings(request: HttpRequest) -> dict[str, str]:
    """
    Exposes the configured CSRF cookie name to templates so front-end JS can
    read the correct cookie regardless of how CSRF_COOKIE_NAME is set. See
    base.html (the <meta> tag) and assets/javascript/csrf.js.
    """
    return {
        "csrf_cookie_name": settings.CSRF_COOKIE_NAME,
    }


def google_analytics_id(request: HttpRequest) -> dict[str, str]:
    """
    Adds google analytics id to all requests
    """
    if settings.GOOGLE_ANALYTICS_ID:
        return {
            "GOOGLE_ANALYTICS_ID": settings.GOOGLE_ANALYTICS_ID,
        }
    else:
        return {}


def dev_auto_login(request: HttpRequest) -> dict[str, bool]:
    if not is_auto_login_enabled():
        return {}
    return {
        "dev_auto_login_enabled": True,
        "dev_auto_login_suppressed": is_auto_login_suppressed(request),
    }


def posthog_settings(request: HttpRequest) -> dict[str, str]:
    """
    Exposes PostHog project key and host to templates when configured.
    """
    if settings.POSTHOG_API_KEY:
        return {
            "POSTHOG_API_KEY": settings.POSTHOG_API_KEY,
            "POSTHOG_HOST": settings.POSTHOG_HOST,
        }
    return {}
