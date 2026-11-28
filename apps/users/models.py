from functools import cached_property

from allauth.account.models import EmailAddress
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    """
    Add additional fields to the user model here.
    """

    def __str__(self) -> str:
        return f"{self.get_full_name()} <{self.email or self.username}>"

    def get_display_name(self) -> str:
        if self.get_full_name().strip():
            return self.get_full_name()
        return self.email or self.username

    @cached_property
    def has_verified_email(self) -> bool:
        return EmailAddress.objects.filter(user=self, verified=True).exists()
