"""
Django settings for Django Boilerplate project.

For more information on this file, see
https://docs.djangoproject.com/en/stable/topics/settings/

For the full list of settings and their values, see
https://docs.djangoproject.com/en/stable/ref/settings/
"""

import os
import sys
import tempfile
from email.utils import formataddr
from pathlib import Path
from typing import Any

import environ
import psycopg
from django.core.exceptions import ImproperlyConfigured
from django.utils.translation import gettext_lazy

# Build paths inside the project like this: BASE_DIR / "subdir".
BASE_DIR = Path(__file__).resolve().parent.parent

env = environ.Env()
env.read_env(os.path.join(BASE_DIR, ".env"))

# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/stable/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = env("SECRET_KEY", default="django-insecure-tqSH9gWpm3BO3HE8FBZMBbvW4pzcZVi1KFmzi1hk")

# SECURITY WARNING: don"t run with debug turned on in production!
DEBUG = env.bool("DEBUG", default=True)

# Note: It is not recommended to set ALLOWED_HOSTS to "*" in production
ALLOWED_HOSTS = env.list("ALLOWED_HOSTS", default=["*"])

# Required when the app is served over HTTPS via a reverse proxy (e.g. Caddy).
# Browser Origin is https://..., but Django sees plain HTTP unless trusted below.
CSRF_TRUSTED_ORIGINS = env.list("CSRF_TRUSTED_ORIGINS", default=[])

# Trust X-Forwarded-Proto from Caddy/nginx so request.is_secure() matches the public URL.
if env.bool("USE_SECURE_PROXY_SSL_HEADER", default=False):
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

# Secure cookies, SSL redirect, and HSTS live in project/settings_production.py, which
# production loads via DJANGO_SETTINGS_MODULE. See the guard at the bottom of this file.


# Application definition

DJANGO_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.sitemaps",
    "django.contrib.messages",
    "django.contrib.postgres",
    "django.contrib.staticfiles",
    "django.contrib.sites",
    "django.forms",
]

# Put your third-party apps here
THIRD_PARTY_APPS = [
    "allauth",  # allauth account/registration management
    "allauth.account",
    "allauth.socialaccount",
    "django_htmx",
    "django_vite",
    "rest_framework",
    "drf_spectacular",
    "waffle",
    "huey.contrib.djhuey",
    "huey.contrib.djhuey.stats",
    "channels",
]

# Put your project-specific apps here
PROJECT_APPS = [
    "apps.users.apps.UserConfig",
    "apps.web.apps.WebConfig",
    "vite_proxy",
]

INSTALLED_APPS = DJANGO_APPS + THIRD_PARTY_APPS + PROJECT_APPS

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "apps.users.middleware.AutoLoginDevUserMiddleware",
    "apps.users.middleware.RedirectAuthenticatedSignupMiddleware",
    "django_htmx.middleware.HtmxMiddleware",
    "allauth.account.middleware.AccountMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "waffle.middleware.WaffleMiddleware",
]


# Template/HTML reload: Vite HMR only (djangoTemplatesFullReload in vite.config.ts). See README.
# django-browser-reload is intentionally unused.
# if DEBUG:
#     INSTALLED_APPS.append("django_browser_reload")
#     MIDDLEWARE.append("django_browser_reload.middleware.BrowserReloadMiddleware")

ROOT_URLCONF = "project.urls"

# used to disable the cache in dev, but turn it on in production.
# more here: https://nickjanetakis.com/blog/django-4-1-html-templates-are-cached-by-default-with-debug-true
_DEFAULT_LOADERS = [
    "django.template.loaders.filesystem.Loader",
    "django.template.loaders.app_directories.Loader",
]

_CACHED_LOADERS = [("django.template.loaders.cached.Loader", _DEFAULT_LOADERS)]

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [
            BASE_DIR / "templates",
        ],
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "apps.web.context_processors.project_meta",
                "apps.web.context_processors.dev_auto_login",
                "apps.web.context_processors.csrf_settings",
                # this line can be removed if not using google analytics
                "apps.web.context_processors.google_analytics_id",
                "apps.web.context_processors.posthog_settings",
            ],
            "loaders": _DEFAULT_LOADERS if DEBUG else _CACHED_LOADERS,
        },
    },
]

WSGI_APPLICATION = "project.wsgi.application"
ASGI_APPLICATION = "project.asgi.application"

# Channels configuration for WebSocket support
CHANNEL_LAYERS = {"default": {"BACKEND": "channels.layers.InMemoryChannelLayer"}}

FORM_RENDERER = "django.forms.renderers.TemplatesSetting"

# Database
# https://docs.djangoproject.com/en/stable/ref/settings/#databases

if "DATABASE_URL" in env:
    DATABASES = {"default": env.db()}
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": env("DJANGO_DATABASE_NAME", default="project"),
            "USER": env("DJANGO_DATABASE_USER", default="postgres"),
            "PASSWORD": env("DJANGO_DATABASE_PASSWORD", default="***"),
            "HOST": env("DJANGO_DATABASE_HOST", default="localhost"),
            "PORT": env("DJANGO_DATABASE_PORT", default="5432"),
        }
    }

# Mongo is document storage for future Django apps. Postgres remains Django's default ORM DB.
# Compose uses the docker-network hostname; host tools override via .env (127.0.0.1).
MONGODB_URL = env("MONGODB_URL", default="mongodb://mongo:27017")
MONGODB_DB = env("MONGODB_DB", default="sailmates")

# Auth and Login

# Django recommends overriding the user model even if you don"t think you need to because it makes
# future changes much easier.
AUTH_USER_MODEL = "users.CustomUser"
LOGIN_URL = "account_login"
LOGIN_REDIRECT_URL = "/"
# After signup only — login still uses LOGIN_REDIRECT_URL ("/"). Bare "/" stays the landing for everyone.
ACCOUNT_SIGNUP_REDIRECT_URL = "/"

# Password validation
# https://docs.djangoproject.com/en/stable/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

# Allauth setup

ACCOUNT_ADAPTER = "apps.users.adapter.EmailAsUsernameAdapter"
ACCOUNT_LOGIN_METHODS = {"email"}
ACCOUNT_SIGNUP_FIELDS = ["email*", "password1*"]

# Allauth-only (not Django EMAIL_SUBJECT_PREFIX). Empty disables prefix; if unset, allauth uses "[{site.name}] ".
ACCOUNT_EMAIL_SUBJECT_PREFIX = ""
ACCOUNT_EMAIL_UNKNOWN_ACCOUNTS = False  # don't send "forgot password" emails to unknown accounts
ACCOUNT_CONFIRM_EMAIL_ON_GET = False
ACCOUNT_UNIQUE_EMAIL = True
# This configures a honeypot field to prevent bots from signing up.
# The ID strikes a balance of "realistic" - to catch bots,
# and "not too common" - to not trip auto-complete in browsers.
# You can change the ID or remove it entirely to disable the honeypot.
ACCOUNT_SIGNUP_FORM_HONEYPOT_FIELD = "phone_number_x"
ACCOUNT_SESSION_REMEMBER = True
ACCOUNT_LOGOUT_ON_GET = False
ACCOUNT_LOGIN_ON_EMAIL_CONFIRMATION = True
ACCOUNT_LOGIN_BY_CODE_ENABLED = False
ACCOUNT_USER_DISPLAY = lambda user: user.get_display_name()  # noqa: E731

ACCOUNT_FORMS = {
    "signup": "apps.users.forms.TermsSignupForm",
}

# User signup configuration: change to "mandatory" to require users to confirm email before signing in.
# or "optional" to send confirmation emails but not require them
ACCOUNT_EMAIL_VERIFICATION = env("ACCOUNT_EMAIL_VERIFICATION", default="none")

AUTHENTICATION_BACKENDS = (
    # Needed to login by username in Django admin, regardless of `allauth`
    "django.contrib.auth.backends.ModelBackend",
    # `allauth` specific authentication methods, such as login by e-mail
    "allauth.account.auth_backends.AuthenticationBackend",
)

# For turnstile captchas
TURNSTILE_KEY = env("TURNSTILE_KEY", default=None)
TURNSTILE_SECRET = env("TURNSTILE_SECRET", default=None)


# Internationalization
# https://docs.djangoproject.com/en/stable/topics/i18n/

LANGUAGE_CODE = "en-us"

TIME_ZONE = "UTC"

USE_I18N = False

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/stable/howto/static-files/

STATIC_ROOT = BASE_DIR / "static_root"
STATIC_URL = "/static/"

STATICFILES_DIRS = [
    BASE_DIR / "static",
]

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        # swap these to use manifest storage to bust cache when files change
        # note: this may break image references in sass/css files which is why it is not enabled by default
        # "BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage",
        "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
    },
}

MEDIA_ROOT = BASE_DIR / "media"
MEDIA_URL = "/media/"

# Vite Integration
DJANGO_VITE = {
    "default": {
        "dev_mode": env.bool("DJANGO_VITE_DEV_MODE", default=DEBUG),
        "dev_server_host": env("DJANGO_VITE_HOST", default="localhost"),
        "dev_server_port": env.int("DJANGO_VITE_PORT", default=5173),
        "dev_server_protocol": env("DJANGO_VITE_PROTOCOL", default="https"),
        "manifest_path": BASE_DIR / "static" / ".vite" / "manifest.json",
    }
}

# Default primary key field type
# https://docs.djangoproject.com/en/stable/ref/settings/#default-auto-field

# future versions of Django will use BigAutoField as the default, but it can result in unwanted library
# migration files being generated, so we stick with AutoField for now.
# change this to BigAutoField if you"re sure you want to use it and aren"t worried about migrations.
DEFAULT_AUTO_FIELD = "django.db.models.AutoField"

# Removes deprecation warning for future compatibility.
# see https://adamj.eu/tech/2023/12/07/django-fix-urlfield-assume-scheme-warnings/ for details.
FORMS_URLFIELD_ASSUME_HTTPS = True

# Email setup

# Public contact address (site metadata). Fastmail: alias to ilia@; Django sends From contact@ via SMTP.
CONTACT_EMAIL = "contact@sailmates.local"

# Dev/lab (DEBUG=True) uses a distinct From display name when SMTP is enabled; subjects are unchanged.
DEFAULT_FROM_EMAIL_NAME = "Sailmates Lab" if DEBUG else "Sailmates"
DEFAULT_FROM_EMAIL = formataddr((DEFAULT_FROM_EMAIL_NAME, CONTACT_EMAIL))
# mail_admins() and error emails use SERVER_EMAIL — keep display name aligned with user-facing mail.
SERVER_EMAIL = DEFAULT_FROM_EMAIL

# Prod: EMAIL_SENDING_ENABLED=true + Fastmail SMTP creds in env (see .env.prod.example).
# Dev/sandbox: unset or false — console backend, no external mail.
EMAIL_SENDING_ENABLED = env.bool("EMAIL_SENDING_ENABLED", default=False)

if EMAIL_SENDING_ENABLED:
    EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
    EMAIL_HOST = env("EMAIL_HOST", default="smtp.fastmail.com")
    EMAIL_PORT = 465
    EMAIL_USE_SSL = True
    EMAIL_USE_TLS = False
    EMAIL_HOST_USER = env("EMAIL_HOST_USER")
    EMAIL_HOST_PASSWORD = env("EMAIL_HOST_PASSWORD")
else:
    EMAIL_BACKEND = env("EMAIL_BACKEND", default="django.core.mail.backends.console.EmailBackend")

# Django admin/manager mail only (not send_mail or allauth).
EMAIL_SUBJECT_PREFIX = "[Sailmates] "

# Django sites

SITE_ID = 1

# Public host for this environment, written into the Site row by apps.web migration 0002.
# Drives absolute URLs in social share meta and allauth emails, so it must match the domain
# users actually browse (no scheme, no trailing slash). Required — migrations fail when unset.
SITE_DOMAIN = env("SITE_DOMAIN", default="")
if len(sys.argv) > 1 and sys.argv[1] == "test" and not SITE_DOMAIN:
    SITE_DOMAIN = "testserver"

# DRF config
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.SessionAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": ("rest_framework.permissions.IsAuthenticated",),
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 100,
}


SPECTACULAR_SETTINGS = {
    "TITLE": "Sailmates",
    "DESCRIPTION": "Sailmates API.",
    "VERSION": "0.1.0",
    "SERVE_INCLUDE_SCHEMA": False,
    "SWAGGER_UI_SETTINGS": {
        "displayOperationId": True,
    },
}
# Redis and cache. Background jobs use Huey (`HUEY_STORAGE`), not Redis.
# `or` treats an empty REDIS_URL as unset so it falls back instead of yielding an empty URL
REDIS_URL = env("REDIS_URL", default=None) or env("REDIS_TLS_URL", default=None)

# Optional runtime environment label (defaults to "dev" when DEBUG else "prod")
RUNTIME_ENV = env("RUNTIME_ENV", default="")

# Dev/sandbox user seeding (see bootstrap_dev_users). Never enable on production.
SEED_DEV_USERS = env.bool("SEED_DEV_USERS", default=False)

DEV_USERS: list[dict[str, Any]] = [
    {
        "email": "admin@sailmates.local",
        "password": env("DEV_ADMIN_PASSWORD", default="admin"),
        "is_superuser": True,
        "is_staff": True,
        "first_name": "Admin",
        "last_name": "Dev",
    },
    {
        "email": "dev@sailmates.local",
        "password": env("DEV_USER_PASSWORD", default="dev"),
        "is_superuser": False,
        "is_staff": False,
        "first_name": "Dev",
        "last_name": "User",
    },
]
# When set to a DEV_USERS email, unauthenticated requests are signed in as that user.
# Intended for cloud-agent / sandbox browsers only — do not enable in production.
AUTO_LOGIN_DEV_USER = env("AUTO_LOGIN_DEV_USER", default="")
if not REDIS_URL:
    REDIS_HOST = env("REDIS_HOST", default="localhost")
    REDIS_PORT = env("REDIS_PORT", default="6379")
    REDIS_URL = f"redis://{REDIS_HOST}:{REDIS_PORT}/0"

DUMMY_CACHE = {
    "BACKEND": "django.core.cache.backends.dummy.DummyCache",
}
REDIS_CACHE = {
    "BACKEND": "django.core.cache.backends.redis.RedisCache",
    "LOCATION": REDIS_URL,
}
CACHES = {
    "default": DUMMY_CACHE if DEBUG else REDIS_CACHE,
}

# Huey storage is explicit — do not key it off DEBUG, or lab-dev would skip the worker.
# Tests always run immediate regardless of the process environment.
HUEY_STORAGE = env("HUEY_STORAGE", default="immediate").strip().lower()
if len(sys.argv) > 1 and sys.argv[1] == "test":
    HUEY_STORAGE = "immediate"
if HUEY_STORAGE not in {"postgres", "immediate"}:
    raise ImproperlyConfigured("HUEY_STORAGE must be 'postgres' or 'immediate'.")


def huey_postgres_connection():
    """Dedicated psycopg connection for PostgresHuey. Do not reuse django.db.connection."""
    db = DATABASES["default"]
    return psycopg.connect(
        dbname=db["NAME"],
        user=db.get("USER") or None,
        password=db.get("PASSWORD") or None,
        host=db.get("HOST") or None,
        port=db.get("PORT") or None,
    )


def _huey_postgres_dsn() -> str:
    database_url = env("DATABASE_URL", default="")
    if database_url:
        return database_url
    db = DATABASES["default"]
    user = db.get("USER") or ""
    password = db.get("PASSWORD") or ""
    host = db.get("HOST") or "localhost"
    port = str(db.get("PORT") or "5432")
    name = db["NAME"]
    if user and password:
        auth = f"{user}:{password}@"
    elif user:
        auth = f"{user}@"
    else:
        auth = ""
    return f"postgresql://{auth}{host}:{port}/{name}"


if HUEY_STORAGE == "postgres":
    HUEY = {
        "huey_class": "huey.PostgresHuey",
        "name": "sailmates",
        "immediate": False,
        "create_tables": False,
        "connection": {"connection": huey_postgres_connection},
        "consumer": {
            "workers": 1,
            "worker_type": "thread",
            "periodic": True,
        },
    }
    HUEY_STATS = {
        "database": _huey_postgres_dsn(),
        "retention_hours": 48,
        "max_events": 2000,
    }
else:
    HUEY = {
        "huey_class": "huey.MemoryHuey",
        "name": "sailmates",
        "immediate": True,
        "immediate_use_memory": True,
    }
    # Shared sqlite file — `:memory:` is a new empty DB per connection, which breaks the dashboard.
    HUEY_STATS = {
        "filename": str(Path(tempfile.gettempdir()) / "sailmates-huey-stats-immediate.db"),
    }


# Pegasus config

# Used in the template context processors to set the project metadata in the HTML.
PROJECT_METADATA = {
    "NAME": gettext_lazy("Sailmates"),
    # No "URL" key: the public host is per-environment and lives in SITE_DOMAIN, which the
    # django.contrib.sites Site row is built from. Use apps.web.meta helpers for absolute URLs.
    "DESCRIPTION": gettext_lazy("Find crew. Share the boat."),
    # Relative static path on purpose: get_image_url makes it absolute against the
    # current django.contrib.sites Site, so dev and prod each get their own domain.
    "IMAGE": "images/favicons/android-chrome-512x512.png",
    "KEYWORDS": ("sailing, crew, yachts, charter, sailmates"),
    "CONTACT_EMAIL": CONTACT_EMAIL,
}

# Protocol used for absolute URLs (social meta images, allauth emails). Defaults to HTTPS
# whenever DEBUG is off, so any non-debug deployment is safe without extra env wiring.
# Dev/sandbox stacks served over plain HTTP keep http://; the dev clone sits behind Caddy TLS
# and overrides this to True in docker-compose.dev.yml.
USE_HTTPS_IN_ABSOLUTE_URLS = env.bool("USE_HTTPS_IN_ABSOLUTE_URLS", default=not DEBUG)

ADMINS = [("Ilia", "ilia@sailmates.local")]

# Add your google analytics ID to the environment to connect to Google Analytics
GOOGLE_ANALYTICS_ID = env("GOOGLE_ANALYTICS_ID", default="")

# PostHog analytics — project API key from PostHog project settings
POSTHOG_API_KEY = env("POSTHOG_API_KEY", default="")
POSTHOG_HOST = env("POSTHOG_HOST", default="https://eu.i.posthog.com")


LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": '[{asctime}] {levelname} "{name}" {message}',
            "style": "{",
            "datefmt": "%d/%b/%Y %H:%M:%S",  # match Django server time format
        },
    },
    "handlers": {
        "console": {"class": "logging.StreamHandler", "formatter": "verbose"},
    },
    "loggers": {
        "django": {
            "handlers": ["console"],
            "level": env("DJANGO_LOG_LEVEL", default="INFO"),
        },
        "apps": {
            "handlers": ["console"],
            "level": env("PROJECT_LOG_LEVEL", default="INFO"),
        },
        "huey": {
            "handlers": ["console"],
            "level": env("PROJECT_LOG_LEVEL", default="INFO"),
        },
    },
}


# Startup guard: any non-debug deployment must run project.settings_production, which holds the
# security checklist settings. The check reads the env var rather than anything defined below it,
# so it stays correct while settings_production star-imports this module: in that case the env var
# already names settings_production and the branch is skipped.
if not DEBUG and os.environ.get("DJANGO_SETTINGS_MODULE", "project.settings") == "project.settings":
    raise ImproperlyConfigured(
        "project.settings was loaded with DEBUG=False. Production settings (secure cookies, "
        "SSL redirect, HSTS) live in project.settings_production — set "
        "DJANGO_SETTINGS_MODULE=project.settings_production, or set DEBUG=True for dev/sandbox."
    )
