"""Hardcoded trip cards for the public landing prototype. No database."""

from django.utils.translation import gettext_lazy as _

MOCK_TRIPS = (
    {
        "slug": "quiet-week-cyclades",
        "title": _("Quiet week, Cyclades"),
        "destination": _("Cyclades, Greece"),
        "dates": _("8 days"),
        "crew": _("Skipper Nikos · Jeanneau 54"),
        "vibe": _("Quiet"),
        "vibe_variant": "neutral",
        "lede": _("Small harbours, early starts, and space to read on deck."),
        "body": (
            _("Nikos keeps the Jeanneau 54 moving with the breeze and parks us where the water is still."),
            _("No flotilla, no scheduled parties — just eight days of islands and a crew that likes quiet watches."),
        ),
    },
    {
        "slug": "family-week-stockholm",
        "title": _("Family week, Stockholm"),
        "destination": _("Stockholm archipelago"),
        "dates": _("3–10 Aug · 7 days"),
        "crew": _("Skipper Ingrid · Hallberg-Rassy 40"),
        "vibe": _("Family"),
        "vibe_variant": "success",
        "lede": _("Short hops, swim ladders, and rocky islands built for kids who want to jump in."),
        "body": (
            _("Ingrid grew up in the skärgård and plans each day around weather, ice cream docks, and an early night."),
            _("The Hallberg-Rassy 40 has a proper galley and a cockpit that fits a family without anyone perched on the rail."),
        ),
    },
    {
        "slug": "trade-wind-surf-canaries",
        "title": _("Trade-wind surf, Canaries"),
        "destination": _("Lanzarote"),
        "dates": _("14 days"),
        "crew": _("Skipper Tom · Lagoon 42"),
        "vibe": _("Surf"),
        "vibe_variant": "warning",
        "lede": _("A catamaran, a board bag, and two weeks of Atlantic trades."),
        "body": (
            _("Tom runs the Lagoon 42 as a basecamp: sail between islands, drop the hook, and paddle out."),
            _("You do not need to be a pro — you do need to be happy getting salty and packing light."),
        ),
    },
    {
        "slug": "sunrise-yoga-gocek",
        "title": _("Sunrise yoga, Gocek"),
        "destination": _("Gocek, Turkey"),
        "dates": _("5–12 Sep · 7 days"),
        "crew": _("Skipper Leyla · Oceanis 51"),
        "vibe": _("Yoga"),
        "vibe_variant": "brand",
        "lede": _("Mats on the foredeck at first light, then a slow sail along the pine coast."),
        "body": (
            _("Leyla keeps the Oceanis 51 in the bays around Göcek where the water is warm and the mornings are still."),
            _("Practice is optional. The point is a week that starts quietly and stays that way."),
        ),
    },
)


def get_mock_trip(slug: str) -> dict | None:
    for trip in MOCK_TRIPS:
        if trip["slug"] == slug:
            return trip
    return None
