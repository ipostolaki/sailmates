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
        "slug": "sailing-yogis-hvar",
        "title": _("Sailing Yogis"),
        "destination": _("Hvar, Croatia"),
        "dates": _("5–12 Sep · 7 days"),
        "vibe": _("Yoga"),
        "vibe_variant": "brand",
        "photo": "images/trips/sunrise-yoga-gocek.jpg",
        "photo_alt": _("Yoga practice on the deck of a sailing yacht"),
        "lede": _("Mats on the foredeck at first light, then a slow sail around Hvar and the Pakleni islands."),
        "body": (
            _("Ana grew up between Split and Hvar. She parks the Kufner 57 in still bays so practice can start before the breeze fills in."),
            _("Mornings are optional yoga on deck. Afternoons are short hops, swims, and pine-scented coves. Evenings stay quiet."),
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
            _("Most legs are a few hours so the morning practice is not rushed by a long passage."),
            _("Hvar town is one night only — the rest of the week is bays with room to roll out mats at sunrise."),
        ),
        "skipper_name": _("Ana"),
        "skipper_facts": (
            _("Grew up sailing the Pakleni; Yachtmaster Coastal and a trained yoga teacher."),
            _("Keeps the mood calm — no loud music, optional practice, early nights."),
            _("Croatian, English, and enough Italian for harbour masters; patient with first-time crew on the helm."),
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
    {
        "slug": "digital-nomads-italy",
        "title": _("Digital Nomads"),
        "destination": _("Tyrrhenian Italy"),
        "dates": _("12–25 Oct · 14 days"),
        "vibe": _("Work & sail"),
        "vibe_variant": "success",
        "photo": "images/trips/quiet-week-cyclades.jpg",
        "photo_alt": _("Sailboat on still water with mountains astern"),
        "lede": _("Deep work in the morning, a passage after lunch, and a new harbour by evening."),
        "body": (
            _("Marco runs the Kufner 57 as a moving studio: stable Wi-Fi, a quiet cockpit until noon, then sails down the Tyrrhenian coast."),
            _("The crew is people who ship work from the boat and still want a proper adventure between stand-ups."),
        ),
        "stops": (
            {"name": "Civitavecchia", "lat": 42.0924, "lng": 11.7946},
            {"name": "Ponza", "lat": 40.8990, "lng": 12.9610},
            {"name": "Ventotene", "lat": 40.7970, "lng": 13.4320},
            {"name": "Ischia", "lat": 40.7350, "lng": 13.9060},
            {"name": "Capri", "lat": 40.5510, "lng": 14.2430},
            {"name": "Amalfi", "lat": 40.6340, "lng": 14.6030},
        ),
        "route_facts": (
            _("Two weeks from Civitavecchia through the Pontine islands to Ischia, Capri, and the Amalfi coast."),
            _("Weekday mornings stay at anchor for focused work; we sail after lunch on legs of three to five hours."),
            _("Marina nights are chosen for decent connectivity; wilder bays fall on weekends."),
        ),
        "skipper_name": _("Marco"),
        "skipper_facts": (
            _("RYA Yachtmaster Offshore; ten seasons between Lazio, Campania, and the Aeolians."),
            _("Treats the boat like a floating office until the sails go up — then it is a passage, not a meeting."),
            _("Italian and English on deck; happy to share the helm once your laptop is stowed."),
        ),
        "boat_name": MOCK_BOAT_NAME,
        "boat_facts": MOCK_BOAT_FACTS,
        "price_per_person": 1890,
        "price_range": _("€1,890 – €2,350 per person"),
        "booking_facts": (
            _("Book 90 or more days ahead and pay within the lower end of the range."),
            _("Early-bird discount is 12% off the upper price; limited to the first four berths."),
            _("10% deposit to reserve; balance due four weeks before embarkation."),
        ),
    },
    {
        "slug": "trade-winds-canaries",
        "title": _("Trade Winds on Tenerife"),
        "destination": _("Canary Islands"),
        "dates": _("3–16 Feb · 14 days"),
        "vibe": _("Traders"),
        "vibe_variant": "warning",
        "photo": "images/trips/trade-wind-surf-canaries.jpg",
        "photo_alt": _("Surfer riding a breaking ocean wave"),
        "lede": _("A two-week Atlantic retreat: markets in the morning, trade-wind sailing when the session closes."),
        "body": (
            _("Pawel runs the Kufner 57 as a quiet basecamp in the trades. Screens stay below during the London and New York opens; the cockpit is for after the close."),
            _("You do not need to be a sailor — you do need to be happy getting off the desk and onto the water."),
        ),
        "stops": (
            {"name": "Playa Blanca", "lat": 28.8630, "lng": -13.8280},
            {"name": "Corralejo", "lat": 28.7380, "lng": -13.8680},
            {"name": "Las Palmas", "lat": 28.1430, "lng": -15.4130},
            {"name": "Tenerife", "lat": 28.4680, "lng": -16.2470},
            {"name": "San Sebastián", "lat": 28.0910, "lng": -17.1100},
        ),
        "route_facts": (
            _("Trade-wind legs link Lanzarote, Fuerteventura, Gran Canaria, a week around Tenerife, then La Gomera."),
            _("Tenerife is the long stop: Santa Cruz for supplies and quiet evenings after the cash close."),
            _("Passage days are timed after the session so you are not underway in the open."),
        ),
        "skipper_name": _("Pawel"),
        "skipper_facts": (
            _("Fifteen years between the Canaries and Portugal; used to crews who need a clock and a quiet cabin."),
            _("Runs the boat as retreat, not a party — screens below, decks clear after the close."),
            _("English, Spanish, and Polish; mellow on sailing skill, strict on rest, safety, and line stowage."),
        ),
        "boat_name": MOCK_BOAT_NAME,
        "boat_facts": MOCK_BOAT_FACTS,
        "price_per_person": 2100,
        "price_range": _("€2,100 – €2,650 per person"),
        "booking_facts": (
            _("Reserve before the New Year and the two-week rate stays at the bottom of the range."),
            _("Early-bird places include a dedicated desk nook in the saloon at no extra charge."),
            _("15% deposit; remainder split into two instalments before departure."),
        ),
    },
)

# Shared gallery for every trip detail page until trips have their own photos.
MOCK_TRIP_GALLERY = tuple(
    {"photo": trip["photo"], "photo_alt": trip["photo_alt"]} for trip in MOCK_TRIPS
) + (
    {
        "photo": "images/trips/family-week-stockholm.jpg",
        "photo_alt": _("Granite shore and pines in a summer archipelago"),
    },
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
