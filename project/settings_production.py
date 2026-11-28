"""Production settings.

Loaded by setting ``DJANGO_SETTINGS_MODULE=project.settings_production`` in the environment
(see ``docker-compose.prod.yml``). Every entrypoint uses ``os.environ.setdefault``, so the env var
wins over the ``project.settings`` fallback.

This module is not optional in production: ``project/settings.py`` refuses to boot with
``DEBUG`` off unless this module is the one Django actually loaded. That assertion exists
because an earlier version of this file was silently never loaded, leaving production
serving session and CSRF cookies without the ``Secure`` flag.

Put settings here when they are structurally prod-only. Settings that merely hold a different
*value* per environment (hosts, URLs, keys, ports) belong in ``settings.py`` read from ``env``.
"""

from django.core.exceptions import ImproperlyConfigured

from .settings import *
from .settings import DEBUG, env

if DEBUG:
    raise ImproperlyConfigured(
        "project.settings_production was loaded with DEBUG=True. Production must run with "
        "DEBUG=False; use project.settings for dev and sandbox stacks."
    )

# Django security checklist settings.
# https://docs.djangoproject.com/en/stable/howto/deployment/checklist/
# Env-overridable so a prod-like environment can relax one of these without a code change.
SESSION_COOKIE_SECURE = env.bool("SESSION_COOKIE_SECURE", default=True)
CSRF_COOKIE_SECURE = env.bool("CSRF_COOKIE_SECURE", default=True)
SECURE_SSL_REDIRECT = env.bool("SECURE_SSL_REDIRECT", default=True)

# HSTS = HTTP Strict Transport Security: a response header telling the browser to never use plain
# HTTP for this domain again, upgrading to HTTPS itself before the request leaves the machine.
# It protects the very first request of a visit, which a redirect cannot.
#
# All three settings below are OFF (matching Django's defaults) — with SECURE_HSTS_SECONDS at 0 no
# header is sent at all. Enabling it carelessly is hard to undo: browsers cache the policy for the
# full max-age and it cannot be revoked server-side.
# Ramp up gradually: 0 (off) -> 60 -> 3600 -> 31536000 once HTTPS is confirmed everywhere.
# Only set the subdomain/preload flags when no subdomain is served over plain HTTP.
SECURE_HSTS_SECONDS = env.int("SECURE_HSTS_SECONDS", default=0)
SECURE_HSTS_INCLUDE_SUBDOMAINS = env.bool("SECURE_HSTS_INCLUDE_SUBDOMAINS", default=False)
SECURE_HSTS_PRELOAD = env.bool("SECURE_HSTS_PRELOAD", default=False)
