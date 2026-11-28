from typing import Any

from allauth.account.models import EmailAddress
from django.conf import settings
from django.core.management.base import BaseCommand

from apps.users.models import CustomUser


class Command(BaseCommand):
    help = "Create or update default dev/sandbox user accounts (idempotent)."

    def handle(self, *args: Any, **options: Any) -> None:
        if not settings.DEBUG and not settings.SEED_DEV_USERS:
            self.stdout.write(
                self.style.WARNING("Skipping bootstrap_dev_users: DEBUG is False and SEED_DEV_USERS is not set.")
            )
            return

        personas = getattr(settings, "DEV_USERS", None) or []
        if not personas:
            self.stdout.write(self.style.WARNING("No DEV_USERS configured; nothing to seed."))
            return

        for persona in personas:
            self._bootstrap_user(persona)

        self.stdout.write(self.style.SUCCESS("Successfully bootstrapped dev users"))

    def _bootstrap_user(self, persona: dict[str, Any]) -> None:
        email = persona["email"].strip()
        password = persona["password"]
        defaults = {
            "username": email,
            "is_active": True,
            "is_staff": bool(persona.get("is_staff", False)),
            "is_superuser": bool(persona.get("is_superuser", False)),
            "first_name": persona.get("first_name", ""),
            "last_name": persona.get("last_name", ""),
        }

        user, created = CustomUser.objects.update_or_create(email=email, defaults=defaults)
        user.set_password(password)
        user.save()

        EmailAddress.objects.update_or_create(
            user=user,
            email=email,
            defaults={"verified": True, "primary": True},
        )

        action = "Created" if created else "Updated"
        roles = []
        if user.is_superuser:
            roles.append("superuser")
        if user.is_staff:
            roles.append("staff")
        role_suffix = f" ({', '.join(roles)})" if roles else ""
        self.stdout.write(self.style.SUCCESS(f"- {action} user: {email}{role_suffix}"))
