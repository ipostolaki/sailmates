"""Hardcoded trip cards for the public landing prototype. No database."""

from django.utils.translation import gettext_lazy as _

# D&D Kufner 57 — specs from the 2023 Kufner brochure and charter listings.
MOCK_BOAT_NAME = _("Kufner 57")
MOCK_BOAT_FACTS = (
    _("Hull 16.78 m, 4.95 m beam, 2.5 m draught; CE Category A and a 110 HP Yanmar."),
    _("Five cabins and five heads: two convertible double/twins aft, two bunk cabins, one triple — ten guest berths plus skipper."),
    _("Furling mainsail 141 m² and 70 m² genoa; teak decks, bow sundeck, 2.05 m saloon headroom, and 720 L of water."),
)

MOCK_TRIPS = (
    {
        "slug": "quiet-week-cyclades",
        "title": _("Quiet week, Cyclades"),
        "destination": _("Cyclades, Greece"),
        "dates": _("8 days"),
        "crew": _("Skipper Nikos · Kufner 57"),
        "vibe": _("Quiet"),
        "vibe_variant": "neutral",
        "photo": "images/trips/quiet-week-cyclades.jpg",
        "photo_alt": _("Sailboat on still water with mountains astern"),
        "lede": _("Small harbours, early starts, and space to read on deck."),
        "body": (
            _("Nikos keeps the Kufner 57 moving with the breeze and parks us where the water is still."),
            _("No flotilla, no scheduled parties — just eight days of islands and a crew that likes quiet watches."),
        ),
        "stops": (
            {"name": "Lavrion", "lat": 37.7144, "lng": 24.0567},
            {"name": "Kea", "lat": 37.6400, "lng": 24.3400},
            {"name": "Syros", "lat": 37.4453, "lng": 24.9428},
            {"name": "Paros", "lat": 37.0853, "lng": 25.1500},
            {"name": "Naxos", "lat": 37.1056, "lng": 25.3767},
            {"name": "Ios", "lat": 36.7230, "lng": 25.2820},
        ),
        "route_facts": (
            _("Six island hops from Lavrion through the Lesser Cyclades."),
            _("Most legs are half-day sails; we favour anchorages with protected swim spots."),
            _("Peak season meltemi is accounted for in the daily plan — no racing the calendar."),
        ),
        "skipper_name": _("Nikos"),
        "skipper_facts": (
            _("RYA Yachtmaster Coastal; twenty seasons in the Aegean."),
            _("Keeps passage plans light and evenings quiet — early starts, early downwind runs."),
            _("Greek and English on deck; happy to teach basic sail trim if you ask."),
        ),
        "boat_name": MOCK_BOAT_NAME,
        "boat_facts": MOCK_BOAT_FACTS,
        "price_per_person": 1450,
        "price_range": _("€1,450 – €1,850 per person"),
        "booking_facts": (
            _("Book 90 or more days ahead and pay within the lower end of the range."),
            _("Early-bird discount is 12% off the upper price; limited to the first four berths."),
            _("10% deposit to reserve; balance due four weeks before embarkation."),
        ),
    },
    {
        "slug": "island-adventure-croatia",
        "title": _("Island adventure, Croatia"),
        "destination": _("Hvar, Croatia"),
        "dates": _("3–10 Aug · 7 days"),
        "crew": _("Skipper Ana · Kufner 57"),
        "vibe": _("Family"),
        "vibe_variant": "success",
        "photo": "images/trips/family-week-stockholm.jpg",
        "photo_alt": _("Granite shore and pines in a summer archipelago"),
        "lede": _("Short hops around Hvar, warm water, and coves built for kids who want to jump in."),
        "body": (
            _("Ana grew up between Split and Hvar and plans each day around weather, gelato ashore, and an early night."),
            _("The Kufner 57 has a proper galley and a cockpit that fits a family without anyone perched on the rail."),
        ),
        "stops": (
            {"name": "Split", "lat": 43.5081, "lng": 16.4402},
            {"name": "Milna", "lat": 43.3267, "lng": 16.5981},
            {"name": "Hvar", "lat": 43.1725, "lng": 16.4414},
            {"name": "Palmižana", "lat": 43.1608, "lng": 16.3986},
            {"name": "Stari Grad", "lat": 43.1847, "lng": 16.5881},
            {"name": "Jelsa", "lat": 43.1614, "lng": 16.6931},
        ),
        "route_facts": (
            _("A week looping Hvar from Split: Brač’s Milna, the Pakleni coves, then Stari Grad and Jelsa."),
            _("Most legs are a few hours; we drop the hook for swims before the afternoon breeze fills in."),
            _("Hvar town is one night only — the rest of the week is bays and small harbours, not the party quay."),
        ),
        "skipper_name": _("Ana"),
        "skipper_facts": (
            _("Grew up sailing the Pakleni; Yachtmaster Coastal and long-time family charter skipper."),
            _("Plans days around shallow coves, swim ladders, and an early night."),
            _("Croatian, English, and enough Italian for harbour masters; patient with first-time crew on the helm."),
        ),
        "boat_name": MOCK_BOAT_NAME,
        "boat_facts": MOCK_BOAT_FACTS,
        "price_per_person": 1290,
        "price_range": _("€1,290 – €1,690 per person"),
        "booking_facts": (
            _("Families booking before 1 May lock summer dates at the lower end of the range."),
            _("Early booking saves 10% when you pay the deposit within 14 days of inquiry."),
            _("One child under 12 sails half price when sharing a cabin with two adults."),
        ),
    },
    {
        "slug": "trade-wind-surf-canaries",
        "title": _("Trade-wind surf, Canaries"),
        "destination": _("Lanzarote"),
        "dates": _("14 days"),
        "crew": _("Skipper Tom · Kufner 57"),
        "vibe": _("Surf"),
        "vibe_variant": "warning",
        "photo": "images/trips/trade-wind-surf-canaries.jpg",
        "photo_alt": _("Surfer riding a breaking ocean wave"),
        "lede": _("A catamaran, a board bag, and two weeks of Atlantic trades."),
        "body": (
            _("Tom runs the Kufner 57 as a basecamp: sail between islands, drop the hook, and paddle out."),
            _("You do not need to be a pro — you do need to be happy getting salty and packing light."),
        ),
        "stops": (
            {"name": "Playa Blanca", "lat": 28.8630, "lng": -13.8280},
            {"name": "Corralejo", "lat": 28.7380, "lng": -13.8680},
            {"name": "Las Palmas", "lat": 28.1430, "lng": -15.4130},
            {"name": "Santa Cruz", "lat": 28.4680, "lng": -16.2470},
            {"name": "San Sebastián", "lat": 28.0910, "lng": -17.1100},
        ),
        "route_facts": (
            _("Trade-wind runs between Lanzarote, Fuerteventura, Gran Canaria, and La Gomera."),
            _("Sailing days are timed so you reach known breaks with afternoon glass or side-on swell."),
            _("The catamaran is the shuttle — boards stay rigged on deck between sessions."),
        ),
        "skipper_name": _("Tom"),
        "skipper_facts": (
            _("Surf-first skipper: fifteen years between Canaries and Portugal."),
            _("Runs the boat as basecamp — anchor, dinghy out, back for sunset rinse."),
            _("English and Spanish; mellow on skill level, strict on safety and line stowage."),
        ),
        "boat_name": MOCK_BOAT_NAME,
        "boat_facts": MOCK_BOAT_FACTS,
        "price_per_person": 2100,
        "price_range": _("€2,100 – €2,650 per person"),
        "booking_facts": (
            _("Reserve before the New Year and the two-week rate stays at the bottom of the range."),
            _("Early-bird places include board-bag stowage at no extra charge."),
            _("15% deposit; remainder split into two instalments before departure."),
        ),
    },
    {
        "slug": "sunrise-yoga-gocek",
        "title": _("Sailing Yogis, Turkey"),
        "destination": _("Gocek, Turkey"),
        "dates": _("5–12 Sep · 7 days"),
        "crew": _("Skipper Leyla · Kufner 57"),
        "vibe": _("Yoga"),
        "vibe_variant": "brand",
        "photo": "images/trips/sunrise-yoga-gocek.jpg",
        "photo_alt": _("Yoga practice on the deck of a sailing yacht"),
        "lede": _("Mats on the foredeck at first light, then a slow sail along the pine coast."),
        "body": (
            _("Leyla keeps the Kufner 57 in the bays around Göcek where the water is warm and the mornings are still."),
            _("Practice is optional. The point is a week that starts quietly and stays that way."),
        ),
        "stops": (
            {"name": "Göcek", "lat": 36.7530, "lng": 28.9440},
            {"name": "Yassıca", "lat": 36.7000, "lng": 28.9300},
            {"name": "Tersane", "lat": 36.6750, "lng": 28.9160},
            {"name": "Fethiye", "lat": 36.6210, "lng": 29.1160},
            {"name": "Gemiler", "lat": 36.5520, "lng": 29.0690},
        ),
        "route_facts": (
            _("Slow days inside the Göcek and Fethiye bays — pine slopes and clear water."),
            _("Morning yoga on the foredeck when the bay is still; sails after breakfast."),
            _("Evenings on the hook in coves with room to swim before dark."),
        ),
        "skipper_name": _("Leyla"),
        "skipper_facts": (
            _("Day skipper and yoga teacher; splits seasons between Turkey and Greece."),
            _("Keeps the mood calm — no loud music policy, optional practice only."),
            _("Turkish, English, and enough German for anchoring commands."),
        ),
        "boat_name": MOCK_BOAT_NAME,
        "boat_facts": MOCK_BOAT_FACTS,
        "price_per_person": 1550,
        "price_range": _("€1,550 – €1,950 per person"),
        "booking_facts": (
            _("Book by 30 June for September sailings and claim a 10% early-bird reduction."),
            _("Deposit is €200 per person; discount applies to the balance, not the deposit."),
            _("Early-bird berths are capped at six — price reverts to the upper range after that."),
        ),
    },
)

# Shared gallery for every trip detail page until trips have their own photos.
MOCK_TRIP_GALLERY = tuple(
    {"photo": trip["photo"], "photo_alt": trip["photo_alt"]} for trip in MOCK_TRIPS
)

# Shared boat photos (Kufner 57 stand-in) until trips have their own yacht shots.
MOCK_BOAT_GALLERY = (
    {
        "photo": "images/kufner57/external_KUFNER-YACHTS-USA-2026-K57-at-Veteran-Yacht-Sales.jpeg",
        "photo_alt": _("Kufner 57 at Veteran Yacht Sales"),
    },  
    {
        "photo": "images/kufner57/interior-saloon.jpg",
        "photo_alt": _("Kufner 57 saloon"),
    },
    {
        "photo": "images/kufner57/interior-kufner-54-b.jpg",
        "photo_alt": _("Kufner 57 interior"),
    },
    {
        "photo": "images/kufner57/interior-kufner-54-d.jpg",
        "photo_alt": _("Kufner 57 companionway"),
    },
    {
        "photo": "images/kufner57/interior-cabin-double-twin.jpg",
        "photo_alt": _("Cabin with a double and a twin berth"),
    },
    {
        "photo": "images/kufner57/interior-cabin-twin-double.jpg",
        "photo_alt": _("Cabin with a twin and a double berth"),
    },
    {
        "photo": "images/kufner57/interior-cabin-twin-bunk.jpg",
        "photo_alt": _("Cabin with twin bunks"),
    },
    {
        "photo": "images/kufner57/interior-cabin-triple-bunk.jpg",
        "photo_alt": _("Cabin with triple bunks"),
    },
)


# Interactive cabin hits on the Kufner 57 plan (from the kufner-prototype branch).
# Photos match MOCK_BOAT_GALLERY interiors. Coordinates are in the deck PNG's pixel space.
MOCK_DECK_PLAN = "images/kufner57/nexus/kufner_deck_mid_resolution.png"
MOCK_DECK_ZONES = (
    {
        "id": "aft-port",
        "title": _("Aft cabin, port"),
        "body": _(
            "Stern cabin on the port side. The berth makes up as a double or as two singles, with an ensuite head."
        ),
        "photo": "images/kufner57/interior-cabin-double-twin.jpg",
        "points": "150,210 280,159 390,142 400,142 400,374 126,374 126,230",
    },
    {
        "id": "aft-stbd",
        "title": _("Aft cabin, starboard"),
        "body": _(
            "Stern cabin on the starboard side. Same convertible berth, with its own ensuite head. Shown here made up as a double."
        ),
        "photo": "images/kufner57/interior-cabin-twin-double.jpg",
        "points": "126,400 400,400 400,626 340,621 280,608 220,590 160,565 126,548",
    },
    {
        "id": "triple",
        "title": _("Triple bunk"),
        "body": _(
            "Port cabin just forward of the saloon. Three single berths, one lower and two upper, and a dedicated head."
        ),
        "photo": "images/kufner57/interior-cabin-triple-bunk.jpg",
        "rect": [1100, 112, 264, 302],
    },
    {
        "id": "twin-stbd",
        "title": _("Twin bunk, starboard"),
        "body": _("Starboard cabin beside the galley. A lower berth and an upper berth, with a dedicated head."),
        "photo": "images/kufner57/interior-cabin-twin-bunk.jpg",
        "rect": [1098, 506, 268, 176],
    },
    {
        "id": "twin-bow",
        "title": _("Twin bunk, bow"),
        "body": _("Port cabin in the bow. A lower berth and an upper berth, with a dedicated head."),
        "photo": "images/kufner57/interior-cabin-twin-bunk.jpg",
        "points": "1500,170 1580,194 1660,216 1740,240 1784,252 1784,328 1660,314 1580,304 1500,294",
    },
    {
        "id": "bow-stbd",
        "title": _("Bow cabin, starboard"),
        "body": _("Starboard cabin in the bow."),
        "photo": "images/kufner57/interior-cabin-twin-bunk.jpg",
        "points": "1680,420 1920,416 1920,482 1880,496 1840,510 1800,524 1760,538 1720,552 1680,567",
    },
    {
        "id": "saloon",
        "title": _("Saloon"),
        "body": _("Port-side saloon, with a dining table and seating for the group."),
        "photo": "images/kufner57/interior-kufner-54-d.jpg",
        "rect": [748, 96, 346, 270],
    },
    {
        "id": "galley",
        "title": _("Galley"),
        "body": _("Starboard galley. Cooker, sink, cold storage, and a counter with stools."),
        "photo": "images/kufner57/interior-saloon.jpg",
        "rect": [650, 426, 444, 258],
    },
)


def get_mock_trip(slug: str) -> dict | None:
    for trip in MOCK_TRIPS:
        if trip["slug"] == slug:
            return {
                **trip,
                "gallery": MOCK_TRIP_GALLERY,
                "boat_gallery": MOCK_BOAT_GALLERY,
                "deck_plan": MOCK_DECK_PLAN,
                "deck_zones": MOCK_DECK_ZONES,
            }
    return None
