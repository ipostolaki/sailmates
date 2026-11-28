from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.db import migrations

HELP = (
    "SITE_DOMAIN is required so absolute URLs (social share meta, allauth emails) point at the "
    "host users actually browse. Set it in .env for this environment — e.g. "
    "SITE_DOMAIN=localhost:8000 for local development — "
    "with no scheme and no trailing slash."
)


def set_site_domain(apps, schema_editor):
    domain = (settings.SITE_DOMAIN or "").strip()
    if not domain:
        raise ImproperlyConfigured(HELP)
    if "://" in domain or "/" in domain:
        raise ImproperlyConfigured(f"SITE_DOMAIN must be a bare host, got {domain!r}. {HELP}")

    Site = apps.get_model("sites", "Site")
    site, _ = Site.objects.get_or_create(id=settings.SITE_ID)
    site.domain = domain
    site.name = str(settings.PROJECT_METADATA["NAME"])[:50]
    site.save()

    # The sites framework caches per process; historical models bypass the signal that clears it.
    from django.contrib.sites.models import Site as LiveSite

    LiveSite.objects.clear_cache()


class Migration(migrations.Migration):
    dependencies = [
        ("web", "0001_initial"),
        ("sites", "0002_alter_domain_unique"),
    ]

    operations = [
        # Not reversible on purpose: the previous domain was environment-specific and is not
        # recoverable from settings. Re-running this migration forward restores the env value.
        migrations.RunPython(set_site_domain, migrations.RunPython.noop),
    ]
