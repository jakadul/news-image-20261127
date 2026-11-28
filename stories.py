# SPDX-License-Identifier: MIT
"""Data for the front page. A new day is a new file: nothing here knows how to draw.

Every figure appears once. layout.py consumes it; news-notes.md is the same data
in prose with a source and a confidence chip per story.
"""

MASTHEAD_DATE = "Friday 27 November 2026"
BRAND = "THE WORLD IN ONE DAY"
STRAP = "Russia fires 155 drones over Ukraine · Iran says tankers hit mines in Hormuz · NZ coalition falls one seat short"

REGIONS = [("N. AMERICA", 8, (36, 92, 160)), ("LATIN AMERICA", 3, (178, 102, 40)),
           ("W. EUROPE", 9, (64, 110, 160)), ("E. EUROPE", 4, (140, 60, 130)),
           ("MIDDLE EAST", 5, (178, 44, 40)), ("E. ASIA", 6, (44, 130, 110)),
           ("S. ASIA", 6, (110, 140, 44)), ("SE ASIA", 3, (70, 150, 170)),
           ("AFRICA", 4, (190, 140, 30)), ("OCEANIA", 6, (90, 90, 160)),
           ("WORLD", 2, (100, 100, 100))]

TIMELINE = [("00:30", "US outages peak 961,000"), ("01:00", "NZ final count 65/130"),
            ("07:00", "Shanghai close: CSI +4.2%"), ("08:06", "Kyiv: 155 drones counted"),
            ("12:15", "Plateau toll hits 17"), ("14:00", "Taiwan campaign ends")]

NUMBERS = [("155", "drones launched at Ukraine overnight"),
           ("110", "of them downed or suppressed"),
           ("$96.57", "Brent crude settle, a three-week high"),
           ("961,000", "US customers in the dark at the peak"),
           ("65 / 130", "NZ coalition seats — 66 needed to govern"),
           ("+4.2%", "CSI 300, its best day since October 2024")]

# (n, kicker, headline, summary, source, chip, scene key)
HEROES = [
    (1, "KYIV · WAR", "Russia fires 155 drones over Ukraine in one night",
     "110 were shot down or suppressed by 08:00; hits at 27 locations, energy and rail sites struck, two killed in Nizhyn.",
     "Ukrainian Air Force · Ukrinform", "REPORTED", "drone"),
    (2, "STRAIT OF HORMUZ · ENERGY", "Iran says tankers hit its mines in Hormuz",
     "Guards say two tankers struck mines off Oman; a projectile hit Saudi Aramco's Jazan refinery. Brent settled $96.57.",
     "Reuters", "REPORTED", "tanker"),
    (3, "WELLINGTON · ELECTION", "NZ coalition falls one seat short in final count",
     "National, ACT and NZ First hold 65 of 130; 66 needed. The Opportunity Party's 7 seats hold the balance.",
     "Electoral Commission · AP · Reuters", "REPORTED", "seats"),
]

ROW1 = [
    (4, "NEW YORK · WEATHER", "Nor'easter leaves 961,000 in the dark",
     "Gusts to 70 mph; 600,000+ still out on Friday after the Thanksgiving storm.",
     "Reuters · PowerOutage.us", "REPORTED", "storm"),
    (5, "KUWAIT CITY · STRIKE", "Kuwait drone strike kills two Italians",
     "Strike hit an air-defence station; Kuwait and Italy blame Iran; Tehran denies it.",
     "CNN · Xinhua", "REPORTED", "radar"),
    (6, "PYONGYANG · NUCLEAR", "Kim orders more nuclear weapons",
     "Kim inspected two nuclear-material factories; urged wider tactical use.",
     "AP · KCNA", "REPORTED", "missile"),
    (7, "NEW YORK · MARKETS", "Wall St caps its best week in 19 months",
     "S&P 500 +1.60% in a half-day session; tech led a rebound from a correction.",
     "NYSE close · CNBC", "REPORTED", "chart_up"),
    (8, "BEIJING · MARKETS", "State-backed rally lifts CSI 300 by 4.2%",
     "Huijin takes a bigger stabilising role; Shanghai +3.7%, STAR 50 +15%.",
     "Reuters · Xinhua", "REPORTED", "skyline"),
]

ROW2 = [
    (9, "BRUSSELS · SUMMIT", "EU summit ends early with no budget deal",
     "No deal on the 2028-34 budget; a EUR 45bn Ukraine loan slips to December.",
     "Xinhua", "REPORTED", "stars"),
    (10, "NEW YORK · PARADE", "Macy's parade postponed — a first",
     "Pushed to Saturday by the storm; first weather postponement in 100 years.",
     "Reuters · AP", "FORECAST", "balloon"),
    (11, "TOKYO · ECONOMY", "Tokyo core inflation quickens to 2.9%",
     "Fastest in 16 months; above the BoJ's 2% target a third straight month.",
     "Reuters", "REPORTED", "chart_up"),
    (12, "GAZA · WAR", "Hamas chief's son survives dawn strike",
     "Izzeldeen al-Hayya survived an Israeli strike, Hamas says; relatives wounded.",
     "Reuters", "CLAIM", "rubble"),
    (13, "PLATEAU STATE · SECURITY", "Gunmen kill at least 17 villagers",
     "Armed men attacked villages in Nigeria's Plateau state, police said.",
     "Reuters", "REPORTED", "shelter"),
]

ALSO = [
    "Taipei — Taiwan campaign ends; 19.65m voters, polls Saturday",
    "Canaries — migrant boat: 8 dead, about 100 people rescued",
    "Durban — MK Party's Phakathi elected mayor, 139 votes to 75",
    "Washington — Trump: I asked Putin to pull back in Europe",
    "Washington — judge orders Voice of America restored",
    "US malls — Black Friday shoppers ditch screens for stores",
    "San José — Costa Rica bars UN rapporteur; UN objects",
    "Mexico City — Mexico challenges SpaceX airspace operations",
    "Quito — Ecuador accuses Colombia of dropping a bomb inside it",
    "Madrid — Sánchez vows to defy the polls before Sunday's vote",
    "Frankfurt — Hernández de Cos wins the race to lead the ECB",
    "Berlin — Bundestag passes EUR 556bn budget, 317-260",
    "Paris — cyberattack forces AFP news agency offline",
    "Tallinn — Estonia scrambles NATO jets on a drone warning",
    "St Petersburg — Ukrainian drones reach region; 45 downed",
    "Moscow — Armenia announces Russian border guards' departure",
    "Riyadh — Saudi-led coalition says 50 Houthi targets destroyed",
    "Washington — US sends a second carrier toward the Middle East",
    "Beijing — China industrial profits grow fastest in 5 months",
    "Delhi — police rescue 164 people from a cyber-fraud racket",
    "Manila — record $6.95bn October trade deficit as imports jump",
    "Rome — FAO and WFP warn hunger will worsen in 16 hotspots",
    "Bissau — Guinea-Bissau delays elections until 2028",
    "Kyiv — grid operator warns of a new attack wave",
    "Baku — BP restarts the Shah Deniz oil station",
    "Khartoum — Sudanese families return to a ruined capital",
    "Dhaka — Bangladesh arrests two senior officers",
    "Karachi — five-storey collapse: 4 dead, 17 missing",
    "Kuala Lumpur — Anwar fights the cost of living",
    "Jakarta — EU and Indonesia finalise a trade pact",
    "Atlanta — judge halts Georgia's 2020 records order",
    "Doha — Rising Stars semi-final: Shaheens v Bangladesh",
    "Solomon Is. — M5.1 quake shakes Malaita",
    "Hanoi — US and Vietnam agree a dioxin clean-up",
    "Pittsburgh — Broncos at Steelers on Black Friday",
    "Bologna — Davis Cup semi-final: Italy v Czechia",
    "United States — 30-year mortgage rate edges up",
    "Australia — Virgin staff strike at four airports",
    "Australia — 3.3t of meth seized from a mothership",
    "New Delhi — cabinet meets on the quota bill",
    "Washington — US and China agree an AI hotline",
    "Global — the dollar sits near a 22-month high",
    "London — UK car output up 4.8% in October",
]


PINS = {1: (128, 36), 2: (150, 52), 3: (236, 108), 4: (50, 42), 5: (143, 48),
        6: (197, 40), 7: (60, 48), 8: (188, 46), 9: (114, 32), 10: (42, 50),
        11: (208, 44), 12: (138, 54), 13: (118, 62)}

STATS = [("20+", "countries hit by Amazon walkouts"), ("$12.9B", "Black Friday online sales, Adobe"),
         ("800,000", "left without power by the storm"), ("2", "killed in the Kuwait drone strike"),
         ("7,000 t", "diesel spilled off Brazil"), ("400,000", "special votes counted in NZ"),
         ("$622M", "US F-16 package cleared for Ukraine")]

DATE_CHECK_LABEL = "DATE CHECK — THESE ARE NOT 27 NOVEMBER"
DATE_CHECK_TAG = "big stories rivals dated wrong"
DATE_CHECK_ITEMS = ["Bangkok refinery blast, 9 hurt — 26 Nov", "Macy's 100th parade postponed — 25 Nov",
                    "Trump 25% India tariff — 26 Nov", "Cairo tanker fire: 31 dead — 25 Nov",
                    "Murmansk governor detained — 25 Nov", "26/11 Mumbai attacks tributes — 26 Nov",
                    "Ramaphosa impeachment report — 26 Nov", "Qantas: Air NZ planes in airport probe — 26 Nov"]

DATE_CHECK = ("Every story on this page happened or was first reported on Friday 27 November 2026 (UTC). "
              "Left out, because they belong to another day: Cairo fuel-tanker fire, 31 dead (Wednesday) · "
              "Shenzhou-24 launch (Wednesday) · Russian corvette sunk at Benghazi (22 Nov).")

HOW_SURE = ("HOW SURE: REPORTED = carried by the day's wires or officials · CLAIM = one side's account, "
            "labelled as such · ONGOING = still unfolding · Scenes are drawn illustrations, not photographs.")

SOURCES = ("Sources: Reuters · AP · AFP · Xinhua · Ukrinform · CNN · Yonhap · AAP · UN News · "
           "Electoral Commission NZ · PowerOutage.us")


def story_count():
    return len(HEROES) + len(ROW1) + len(ROW2) + len(ALSO)


def region_total():
    return sum(c for _, c, _ in REGIONS)
