from django.contrib.auth.decorators import user_passes_test
from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie

from .mock_trips import MOCK_TRIPS, get_mock_trip


@ensure_csrf_cookie
def home(request) -> HttpResponse:
    """Public landing page for both anonymous and authenticated visitors."""
    return render(request, "web/landing_page.html", {"trips": MOCK_TRIPS})


def trip_detail(request, slug: str) -> HttpResponse:
    """Public mock trip page. No database."""
    trip = get_mock_trip(slug)
    if trip is None:
        raise Http404()
    return render(
        request,
        "web/trip_detail.html",
        {"trip": trip, "page_title": trip["title"]},
    )


@user_passes_test(lambda u: u.is_superuser)
def simulate_error(request) -> HttpResponse:
    raise RuntimeError("This is a simulated error.")
