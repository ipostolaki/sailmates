from django.urls import reverse

from apps.users.models import CustomUser

from .base import TestViewBase


class TestBasicViews(TestViewBase):
    def test_landing_page(self):
        response = self._assert_200(reverse("web:home"))
        self.assertTemplateUsed(response, "web/landing_page.html")
        self.assertContains(response, "Sign up")
        self.assertContains(response, "Log in")

    def test_landing_page_authenticated_stays_on_landing(self):
        user = CustomUser.objects.create_user(username="landing@example.com", password="12345")
        self.client.force_login(user)
        response = self._assert_200(reverse("web:home"))
        self.assertTemplateUsed(response, "web/landing_page.html")
        self.assertContains(response, "Account")
        self.assertContains(response, "Log out")
        self.assertNotContains(response, 'value="signup"')

    def test_signup(self):
        response = self._assert_200(reverse("account_signup"))
        self.assertContains(response, "Sign Up")
        self.assertContains(response, reverse("account_login"))

    def test_login(self):
        self._assert_200(reverse("account_login"))

    def test_terms(self):
        self._assert_200(reverse("web:terms"))

    def test_robots(self):
        self._assert_200(reverse("web:robots.txt"))

    def _assert_200(self, url):
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        return response
