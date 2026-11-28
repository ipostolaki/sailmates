from django.urls import reverse

from apps.users.models import CustomUser

from .base import TestViewBase


class TestBasicViews(TestViewBase):
    def test_landing_page(self):
        response = self._assert_200(reverse("web:home"))
        self.assertTemplateUsed(response, "web/landing_page.html")
        self.assertContains(response, "Quiet week, Cyclades")
        self.assertContains(
            response, reverse("web:trip_detail", args=["quiet-week-cyclades"])
        )
        self.assertNotContains(response, "Party flotilla, Split")
        self.assertContains(response, "images/trips/quiet-week-cyclades.jpg")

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

    def test_trip_detail(self):
        url = reverse("web:trip_detail", args=["quiet-week-cyclades"])
        response = self._assert_200(url)
        self.assertTemplateUsed(response, "web/trip_detail.html")
        self.assertContains(response, "Quiet week, Cyclades")
        self.assertContains(response, "Your skipper")
        self.assertContains(response, "The boat")
        self.assertContains(response, "Route")
        self.assertContains(response, "Nikos")
        self.assertContains(response, "Kufner 57")
        self.assertContains(response, "16.78 m")
        self.assertContains(response, "Join us")
        self.assertContains(response, "€1,450 – €1,850 per person")
        self.assertContains(response, reverse("web:trip_reserve", args=["quiet-week-cyclades"]))
        self.assertContains(response, reverse("web:home"))
        self.assertContains(response, "<wa-carousel")
        self.assertContains(response, "mouse-dragging")
        self.assertContains(response, "images/trips/quiet-week-cyclades.jpg")
        self.assertContains(response, "images/trips/family-week-stockholm.jpg")
        self.assertContains(response, "images/kufner57/interior-saloon.jpg")
        self.assertContains(response, 'id="trip-map"')
        self.assertContains(response, "Lavrion")
        self.assertContains(response, "37.7144")

    def test_trip_detail_unknown_slug_is_404(self):
        response = self.client.get(reverse("web:trip_detail", args=["not-a-trip"]))
        self.assertEqual(response.status_code, 404)

    def test_trip_reserve(self):
        url = reverse("web:trip_reserve", args=["quiet-week-cyclades"])
        response = self._assert_200(url)
        self.assertTemplateUsed(response, "web/trip_reserve.html")
        self.assertContains(response, "Reserve")
        self.assertContains(response, "Quiet week, Cyclades")
        self.assertContains(response, reverse("web:trip_detail", args=["quiet-week-cyclades"]))
        self.assertContains(response, "images/kufner57/nexus/kufner_deck_mid_resolution.png")
        self.assertContains(response, "images/kufner57/interior-cabin-double-twin.jpg")
        self.assertContains(response, "images/kufner57/interior-saloon.jpg")
        self.assertContains(response, "Aft cabin, port")
        self.assertContains(response, "Triple bunk")
        self.assertContains(response, "Order")
        self.assertContains(response, 'id="trip-reserve-hits"')
        self.assertContains(response, 'id="trip-reserve-zones"')

    def test_trip_reserve_unknown_slug_is_404(self):
        response = self.client.get(reverse("web:trip_reserve", args=["not-a-trip"]))
        self.assertEqual(response.status_code, 404)

    def test_terms(self):
        self._assert_200(reverse("web:terms"))

    def test_robots(self):
        self._assert_200(reverse("web:robots.txt"))

    def _assert_200(self, url):
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        return response
