from __future__ import annotations

from django.conf import settings


def runtime_env_label() -> str:
    """Return the process runtime environment label (e.g. dev, prod, lab)."""
    configured = getattr(settings, "RUNTIME_ENV", "") or ""
    if configured.strip():
        return configured.strip()
    return "dev" if settings.DEBUG else "prod"
