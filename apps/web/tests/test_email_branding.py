from django.contrib.sites.models import Site
from django.template.loader import render_to_string

from apps.web.email_branding import branded_email_context

from .base import TestViewBase


class TestEmailBranding(TestViewBase):
    def test_branded_email_context_includes_urls(self):
        ctx = branded_email_context()
        self.assertIn("site_url", ctx)
        self.assertIn("header_image_url", ctx)
        self.assertIn("android-chrome-512x512", ctx["header_image_url"])
        self.assertEqual(ctx["contact_email"], "contact@sailmates.local")

    def test_password_reset_html_uses_branded_base(self):
        site = Site.objects.get_current()
        html = render_to_string(
            "account/email/password_reset_key_message.html",
            {
                **branded_email_context(),
                "current_site": site,
                "password_reset_url": "https://example.com/accounts/password/reset/key/abc/",
            },
        )
        self.assertIn("Reset Password", html)
        self.assertIn("password/reset/key/abc/", html)
        self.assertNotIn("#3273dc", html)
