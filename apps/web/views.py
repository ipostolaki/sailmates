from django.contrib.auth.decorators import user_passes_test
from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.utils.translation import gettext as _
from django.views.decorators.csrf import ensure_csrf_cookie

from .mock_trips import MOCK_TRIPS, get_mock_trip


def _signed_up(request) -> bool:
    if request.method != "POST":
        return False
    return bool((request.POST.get("email") or "").strip())


@ensure_csrf_cookie
def home(request) -> HttpResponse:
    """Public landing page for both anonymous and authenticated visitors."""
    return render(
        request,
        "web/landing_page.html",
        {
            "trips": MOCK_TRIPS,
            "signed_up": _signed_up(request),
            "page_title": _("Choose your vibe. Join your tribe."),
        },
    )


def trip_detail(request, slug: str) -> HttpResponse:
    """Public mock trip page. No database."""
    trip = get_mock_trip(slug)
    if trip is None:
        raise Http404()
    return render(
        request,
        "web/trip_detail.html",
        {"trip": trip, "page_title": trip["title"], "signed_up": _signed_up(request)},
    )


def trip_reserve(request, slug: str) -> HttpResponse:
    """Cabin selection on the Kufner 57 plan for a mock trip."""
    trip = get_mock_trip(slug)
    if trip is None:
        raise Http404()
    return render(
        request,
        "web/trip_reserve.html",
        {"trip": trip, "page_title": trip["title"]},
    )


@user_passes_test(lambda u: u.is_superuser)
def simulate_error(request) -> HttpResponse:
    raise RuntimeError("This is a simulated error.")
