from allauth.account.models import EmailAddress
from django.core.management import call_command
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from apps.users.auto_login import SUPPRESS_DEV_AUTO_LOGIN_COOKIE, SUPPRESS_DEV_AUTO_LOGIN_VALUE
from apps.users.models import CustomUser

DEV_USERS = [
    {
        "email": "admin@sailmates.local",
        "password": "admin-pass",
        "is_superuser": True,
        "is_staff": True,
        "first_name": "Admin",
        "last_name": "Dev",
    },
    {
        "email": "dev@sailmates.local",
        "password": "dev-pass",
        "is_superuser": False,
        "is_staff": False,
        "first_name": "Dev",
        "last_name": "User",
    },
]


@override_settings(DEBUG=True, SEED_DEV_USERS=False, DEV_USERS=DEV_USERS)
class BootstrapDevUsersCommandTest(TestCase):
    def test_first_run_creates_users_with_verified_email(self):
        call_command("bootstrap_dev_users")

        admin = CustomUser.objects.get(email="admin@sailmates.local")
        self.assertEqual(admin.username, "admin@sailmates.local")
        self.assertTrue(admin.is_superuser)
        self.assertTrue(admin.is_staff)
        self.assertTrue(admin.check_password("admin-pass"))
        self.assertTrue(
            EmailAddress.objects.filter(
                user=admin, email="admin@sailmates.local", verified=True, primary=True
            ).exists()
        )

        dev = CustomUser.objects.get(email="dev@sailmates.local")
        self.assertEqual(dev.username, "dev@sailmates.local")
        self.assertFalse(dev.is_superuser)
        self.assertFalse(dev.is_staff)
        self.assertTrue(dev.check_password("dev-pass"))
        self.assertTrue(
            EmailAddress.objects.filter(user=dev, email="dev@sailmates.local", verified=True, primary=True).exists()
        )

    def test_second_run_is_idempotent_and_updates_password(self):
        call_command("bootstrap_dev_users")
        call_command("bootstrap_dev_users")

        self.assertEqual(CustomUser.objects.filter(email="admin@sailmates.local").count(), 1)
        self.assertEqual(
            EmailAddress.objects.filter(email="admin@sailmates.local").count(),
            1,
        )

        with override_settings(
            DEBUG=True,
            DEV_USERS=[
                {
                    "email": "admin@sailmates.local",
                    "password": "new-admin-pass",
                    "is_superuser": True,
                    "is_staff": True,
                }
            ],
        ):
            call_command("bootstrap_dev_users")

        admin = CustomUser.objects.get(email="admin@sailmates.local")
        self.assertTrue(admin.check_password("new-admin-pass"))

    @override_settings(DEBUG=False, SEED_DEV_USERS=False)
    def test_skipped_when_not_debug_and_seed_unset(self):
        call_command("bootstrap_dev_users")
        self.assertEqual(CustomUser.objects.count(), 0)

    @override_settings(DEBUG=False, SEED_DEV_USERS=True, DEV_USERS=DEV_USERS)
    def test_runs_when_seed_dev_users_true(self):
        call_command("bootstrap_dev_users")
        self.assertTrue(CustomUser.objects.filter(email="dev@sailmates.local").exists())


@override_settings(
    DEBUG=True,
    SEED_DEV_USERS=False,
    AUTO_LOGIN_DEV_USER="dev@sailmates.local",
    DEV_USERS=DEV_USERS,
)
class AutoLoginDevUserMiddlewareTest(TestCase):
    def setUp(self):
        call_command("bootstrap_dev_users")
        self.client = Client()

    def test_anonymous_request_is_auto_logged_in(self):
        self.client.get("/")
        user_id = self.client.session.get("_auth_user_id")
        self.assertIsNotNone(user_id)
        self.assertEqual(
            CustomUser.objects.get(pk=user_id).email,
            "dev@sailmates.local",
        )

    @override_settings(DEBUG=False, SEED_DEV_USERS=False, AUTO_LOGIN_DEV_USER="dev@sailmates.local")
    def test_auto_login_disabled_outside_dev_seed_gate(self):
        self.client.get("/")
        self.assertIsNone(self.client.session.get("_auth_user_id"))

    def test_logout_suppresses_auto_login(self):
        self.client.get("/")
        self.assertIsNotNone(self.client.session.get("_auth_user_id"))

        self.client.post(reverse("account_logout"))
        suppress_cookie = self.client.cookies.get(SUPPRESS_DEV_AUTO_LOGIN_COOKIE)
        self.assertIsNotNone(suppress_cookie)
        self.assertEqual(suppress_cookie.value, SUPPRESS_DEV_AUTO_LOGIN_VALUE)

        self.client.get("/")
        self.assertIsNone(self.client.session.get("_auth_user_id"))

    def test_enable_dev_auto_login_restores_auto_login(self):
        self.client.get("/")
        self.client.post(reverse("account_logout"))
        self.assertIsNone(self.client.session.get("_auth_user_id"))

        self.client.get(reverse("users:enable_dev_auto_login"))
        self.client.get("/")
        user_id = self.client.session.get("_auth_user_id")
        self.assertIsNotNone(user_id)
        self.assertEqual(
            CustomUser.objects.get(pk=user_id).email,
            "dev@sailmates.local",
        )

    def test_manual_login_clears_auto_login_suppression(self):
        self.client.get("/")
        self.client.post(reverse("account_logout"))
        self.client.get("/")
        self.assertIsNone(self.client.session.get("_auth_user_id"))

        self.client.login(username="admin@sailmates.local", password="admin-pass")
        self.client.get("/")
        self.assertEqual(
            CustomUser.objects.get(pk=self.client.session["_auth_user_id"]).email,
            "admin@sailmates.local",
        )

        self.client.post(reverse("account_logout"))
        self.client.get("/")
        self.assertIsNone(self.client.session.get("_auth_user_id"))
