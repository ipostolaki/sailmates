from django.conf import settings
from django.templatetags.static import static

from apps.web.meta import absolute_url

HEADER_IMAGE_STATIC_PATH = "images/favicons/android-chrome-512x512.png"


def branded_email_context() -> dict[str, str]:
    """Shared template context for HTML emails (allauth, previews)."""
    return {
        "site_url": absolute_url("/"),
        "header_image_url": absolute_url(static(HEADER_IMAGE_STATIC_PATH)),
        "contact_email": settings.CONTACT_EMAIL,
    }
