#!/usr/bin/env python3
"""Refresh site inventory from live RE/MAX listings for the team.

Uses data/properties.json (SEO paths) + RE/MAX inscription details to:
- generate missing SEO detail pages + legacy redirect stubs
- rebuild proprietes.html cards
- fill the homepage featured cards and the maisons-a-vendre grids
- update King O 304 rental price on its existing page
- regenerate sitemap.xml + vercel redirects

Pass --local-pages to rebuild index.html and maisons-a-vendre/*.html
from the cards already in proprietes.html, without calling RE/MAX.

Discovery covers every team broker in scripts/team_brokers.py: Pierre-Olivier
Chiasson, Marco De Francesco and Jade Sirois. A co-listed property is stored
once, keyed by Centris number. Jade's fiche title stays
« Courtière immobilière résidentielle ». Listings that Centris shows for the
team but that the RE/MAX inscriptions API does not return are kept via
data/centris_pinned.json. Two active inscriptions at the same civic address
(a house and a lot, for example) keep distinct URL slugs.

Listing pages live under /ca/qc/{ville}/{secteur}/{rue}/. Every internal
link in the template is root-absolute (starts with /) so it still resolves
from that depth. Pass --rewrite-links to fix existing pages offline,
without calling Centris or RE/MAX.
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata
from html import escape as html_escape
from pathlib import Path

import requests

from centris_listing import detail_for_uls, load_pinned_records, protected_jobs
from team_brokers import AGENCY_NAME, TEAM_BROKERS, TEAM_BY_MEMBER

ROOT = Path(__file__).resolve().parent.parent
BASE_URL = "https://chiassondefrancesco.ca"
REMAX_API = "https://api.remax-quebec.com/api/"
DEFAULT_REMAX_API_KEY = "c4dWcBkE#RL78Y@zg4Y06M$qrOJAeh7Fwv!Z9T4Q1f@zZ"
DEFAULT_BROKER_IDAGENT = 24115

SOLD_REDIRECT = """<!DOCTYPE html>
<html lang="fr-CA">
<head>
  <meta charset="utf-8">
  <title>Propriété vendue : redirection…</title>
  <meta name="robots" content="noindex, follow">
  <link rel="canonical" href="{canonical}">
  <meta http-equiv="refresh" content="0; url={canonical}">
  <script>window.location.replace("{canonical}");</script>
  <script src="/src/assets/js/consent-pixel.js"></script>
</head>
<body>
  <p>Cette propriété a été vendue. <a href="{canonical}">Voir nos propriétés disponibles</a>.</p>
</body>
</html>
"""

LEGACY_REDIRECT = """<!DOCTYPE html>
<html lang="fr-CA">
<head>
  <meta charset="utf-8">
  <title>Redirection…</title>
  <link rel="canonical" href="{canonical}">
  <meta http-equiv="refresh" content="0; url={canonical}">
  <script>window.location.replace("{canonical}");</script>
  <script src="/src/assets/js/consent-pixel.js"></script>
</head>
<body>
  <p>Cette fiche a déménagé. <a href="{canonical}">Continuer vers la nouvelle adresse</a>.</p>
</body>
</html>
"""

_ATTR_RE = re.compile(
    r'(?P<attr>\b(?:href|src|poster)\s*=\s*)(?P<q>["\'])(?P<url>[^"\']*)(?P=q)',
    re.IGNORECASE,
)
_SRCSET_RE = re.compile(
    r'(?P<attr>\bsrcset\s*=\s*)(?P<q>["\'])(?P<val>[^"\']*)(?P=q)',
    re.IGNORECASE,
)


def root_absolute_url(url: str) -> str:
    """Turn a same-site relative URL into a root-absolute path.

    Absolute, protocol-relative, hash, and non-http schemes are left as-is.
    Parent segments (../) collapse against the site root, which is what a
    link on a nested listing page must do.
    """
    raw = url.strip()
    if not raw:
        return url
    lower = raw.lower()
    if lower.startswith(("#", "mailto:", "tel:", "sms:", "data:", "javascript:")):
        return url
    if lower.startswith(("http://", "https://", "//")):
        return url
    if raw.startswith("/"):
        return url
    path = raw
    while path.startswith("./"):
        path = path[2:]
    parts: list[str] = []
    for part in path.split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            if parts:
                parts.pop()
            continue
        parts.append(part)
    if not parts:
        return "/"
    return "/" + "/".join(parts)


def absolutize_internal_attrs(html: str) -> str:
    """Rewrite relative href/src/poster/srcset values to root-absolute URLs."""

    def repl_attr(match: re.Match) -> str:
        url = match.group("url")
        new = root_absolute_url(url)
        if new == url:
            return match.group(0)
        return f'{match.group("attr")}{match.group("q")}{new}{match.group("q")}'

    def repl_srcset(match: re.Match) -> str:
        value = match.group("val")
        changed = False
        pieces: list[str] = []
        for part in value.split(","):
            raw = part.strip()
            if not raw:
                pieces.append(part)
                continue
            bits = raw.split()
            new_url = root_absolute_url(bits[0])
            if new_url != bits[0]:
                changed = True
                bits[0] = new_url
            lead = part[: len(part) - len(part.lstrip())]
            pieces.append(lead + " ".join(bits))
        if not changed:
            return match.group(0)
        return f'{match.group("attr")}{match.group("q")}{",".join(pieces)}{match.group("q")}'

    html = _ATTR_RE.sub(repl_attr, html)
    return _SRCSET_RE.sub(repl_srcset, html)


def rewrite_existing_listing_links() -> list[Path]:
    """Fix relative internal links on listing pages already on disk.

    Does not fetch Centris or RE/MAX and does not alter other markup.
    """
    changed: list[Path] = []
    root = ROOT / "ca"
    if not root.exists():
        return changed
    for path in sorted(root.rglob("index.html")):
        text = path.read_text(encoding="utf-8")
        updated = absolutize_internal_attrs(text)
        if updated != text:
            path.write_text(updated, encoding="utf-8")
            changed.append(path)
    return changed

BED_SVG = (
    '<svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">'
    '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" '
    'd="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 '
    '01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6">'
    "</path></svg>"
)
BATH_SVG = (
    '<svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">'
    '<path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" '
    'd="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z">'
    "</path></svg>"
)


def api_key() -> str:
    import os

    return os.environ.get("REMAX_API_KEY") or DEFAULT_REMAX_API_KEY


def slugify(value: str) -> str:
    text = unicodedata.normalize("NFKD", value or "")
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.lower().replace("&", " et ")
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-") or "centre"


def city_and_sector_from_address(addr: dict) -> tuple[str, str]:
    muni = (addr.get("municipalite") or "").strip()
    city_raw = muni.split("(")[0].strip() or "quebec"
    sector = "centre"
    paren = re.findall(r"\(([^)]+)\)", muni)
    if paren:
        sector = slugify(paren[-1])
    return slugify(city_raw), sector


def street_slug_from_address(addr: dict) -> str:
    civ = (addr.get("noCiviqueDebut") or "").strip()
    rue = (addr.get("nomRueComplet") or "").strip()
    apt = (addr.get("appartement") or "").strip()
    base = f"{civ} {rue}".strip()
    if apt:
        base = f"{base} app {apt}"
    return slugify(base) or "propriete"


def public_path(listing: dict) -> str:
    return (
        f"/{listing['country']}/{listing['province']}/{listing['city']}/"
        f"{listing['sector']}/{listing['street']}/"
    )


def canonical_url(listing: dict) -> str:
    return BASE_URL + public_path(listing)


CITY_DISPLAY = {
    "sherbrooke": "Sherbrooke",
    "magog": "Magog",
    "windsor": "Windsor",
    "saint-isidore-de-clifton": "Saint-Isidore-de-Clifton",
    "saint-alexis-des-monts": "Saint-Alexis-des-Monts",
    "cookshire-eaton": "Cookshire-Eaton",
    "quebec": "Québec",
    "montreal": "Montréal",
    "milan": "Milan",
    "coaticook": "Coaticook",
}

REGION_ANCHORS = {
    "sherbrooke": "Quartiers de Sherbrooke",
    "magog": "Courtier immobilier à Magog",
    "orford": "Courtier immobilier à Orford",
    "bromont": "Courtier immobilier à Bromont",
    "north-hatley": "Courtier immobilier à North Hatley",
    "rock-forest": "Courtier immobilier à Rock Forest",
    "les-nations": "Courtier immobilier aux Nations (Sherbrooke)",
    "fleurimont": "Courtier immobilier à Fleurimont",
    "lennoxville": "Courtier immobilier à Lennoxville",
    "windsor": "Courtier immobilier à Windsor",
    "cookshire-eaton": "Courtier immobilier à Cookshire-Eaton",
    "saint-isidore-de-clifton": "Courtier immobilier à Saint-Isidore-de-Clifton",
    "mont-bellevue": "Courtier immobilier à Mont-Bellevue",
    "milan": "Courtier immobilier à Milan",
    "coaticook": "Courtier immobilier à Coaticook",
    "quebec": "Courtier immobilier à Québec",
    "montreal": "Courtier immobilier à Montréal",
    "saint-alexis-des-monts": "Courtier immobilier à Saint-Alexis-des-Monts",
}


def listing_kind(detail: dict) -> str:
    """Same Centris label for the title and the H1.

    Category wins when it names a different type than property_kind
    (Fermette vs Maison à étages). Otherwise keep the more precise kind.
    """
    category = fr_text(detail.get("category"))
    kind = fr_text(detail.get("property_kind"), "Propriété")
    if category and category not in kind and kind not in category:
        return category
    return kind


def municipality_label(detail: dict, listing: dict) -> str:
    addr = detail.get("address") or {}
    if isinstance(addr, dict):
        muni = (addr.get("municipalite") or "").split("(")[0].strip()
        if muni:
            return muni
    slug = listing.get("city") or ""
    return CITY_DISPLAY.get(slug, slug.replace("-", " ").title())


TEAM_NAME = "Équipe Chiasson De Francesco"


def build_page_title(share_title: str, headline: str, city: str) -> str:
    # Team name first in the title when it fits, short "CDF" suffix otherwise.
    for base in (share_title, f"{headline} à {city}"):
        candidate = f"{base} | {TEAM_NAME}"
        if len(candidate) <= 70:
            return candidate
    page_title = f"{share_title} | CDF"
    if len(page_title) > 60:
        page_title = f"{headline} à {city} | CDF"
    return page_title


def image_dimensions(path: Path) -> tuple[int, int] | None:
    if not path.exists():
        return None
    data = path.read_bytes()[:64]
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        import struct

        raw = path.read_bytes()
        return struct.unpack(">II", raw[16:24])
    if data[:2] == b"\xff\xd8":
        import struct

        raw = path.read_bytes()
        i = 2
        while i < len(raw) - 8:
            if raw[i] != 0xFF:
                i += 1
                continue
            marker = raw[i + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                height, width = struct.unpack(">HH", raw[i + 5 : i + 9])
                return width, height
            if marker in (0xD8, 0xD9):
                i += 2
                continue
            seglen = struct.unpack(">H", raw[i + 2 : i + 4])[0]
            i += 2 + seglen
    return None


def sector_block(city_slug: str, city_label: str) -> str:
    links: list[str] = []
    if (ROOT / "regions" / f"{city_slug}.html").exists():
        label = REGION_ANCHORS.get(city_slug, f"Courtier immobilier à {city_label}")
        links.append(
            f'<li><a href="/regions/{city_slug}.html" class="text-brand-navy font-medium hover:text-brand-red">{label}</a></li>'
        )
    if (ROOT / f"article-vendre-acheter-{city_slug}.html").exists():
        links.append(
            '<li><a href="/article-vendre-acheter-'
            + city_slug
            + '.html" class="text-brand-navy font-medium hover:text-brand-red">'
            + f"Vendre ou acheter à {city_label} : quoi savoir</a></li>"
        )
    if not links:
        return ""
    return f"""
          <section class="bg-white border border-gray-200 rounded-2xl p-8" id="secteur">
            <h2 class="font-heading text-2xl font-bold text-brand-navy mb-4">Secteur</h2>
            <ul class="space-y-2">
              {"".join(links)}
            </ul>
          </section>"""


def sector_label(sector: str) -> str:
    return sector.replace("-", " ").title().replace("La Cite Limoilou", "La Cité-Limoilou")


def badge_for(detail: dict) -> tuple[str, str]:
    if detail.get("is_rental"):
        return "Location", "bg-purple-700"
    cat = (detail.get("category") or {}).get("fr") or ""
    kind = (detail.get("property_kind") or {}).get("fr") or ""
    if "Terrain" in cat or "Terrain" in kind:
        return "Terrain", "bg-green-600"
    if "Ferme" in cat or "Fermette" in kind:
        return "Résidentiel", "bg-brand-navy"
    if "Multi" in cat or "Plex" in kind:
        return "Multi-Plex", "bg-brand-navy"
    if "Commercial" in cat or "Industriel" in kind or "Fonds" in kind or "Co-propriété" in kind:
        return "Commercial", "bg-brand-navy"
    return "Résidentiel", "bg-brand-navy"


def format_price_html(detail: dict) -> str:
    display = ((detail.get("display_price") or {}).get("fr") or "").strip()
    if detail.get("is_rental"):
        # "1 200$ par mois" -> "1 200 $ /mois"
        m = re.match(r"([\d\s]+)\s*\$", display)
        amount = m.group(1).strip() if m else display.replace("$", "").strip()
        return f'{amount} $ <span class="text-sm font-normal text-gray-600">/mois</span>'
    if "+TPS/TVQ" in display or "+ TPS/TVQ" in display:
        base = display.replace("+TPS/TVQ", "").replace("+ TPS/TVQ", "").replace("$", "").strip()
        return f'{base} $ <span class="text-xs text-gray-500 font-normal">+TPS/TVQ</span>'
    if display.endswith("$"):
        return display[:-1].strip() + " $"
    return display or "Sur demande"


def format_price_plain(detail: dict) -> str:
    display = ((detail.get("display_price") or {}).get("fr") or "").strip()
    if detail.get("is_rental"):
        m = re.match(r"([\d\s]+)\s*\$", display)
        return (m.group(1).strip() + " $") if m else display
    return display.replace("$", " $").replace("  $", " $") if display else "Sur demande"


def numeric_price(detail: dict) -> str:
    if detail.get("is_rental") and detail.get("price_rental"):
        return str(int(detail["price_rental"]))
    if detail.get("price_sale"):
        return str(int(detail["price_sale"]))
    return "0"


def fr_text(obj, default: str = "") -> str:
    if obj is None:
        return default
    if isinstance(obj, dict):
        return (obj.get("fr") or obj.get("en") or default).strip()
    return str(obj).strip() or default


def address_display(detail: dict) -> str:
    addr = detail.get("address") or {}
    display = addr.get("display") if isinstance(addr, dict) else None
    if isinstance(display, dict):
        return fr_text(display)
    if isinstance(addr, dict) and addr.get("municipalite"):
        parts = []
        civ = addr.get("noCiviqueDebut") or ""
        rue = addr.get("nomRueComplet") or ""
        apt = addr.get("appartement") or ""
        street = f"{civ} {rue}".strip()
        if apt:
            street = f"{street}, app. {apt}"
        muni = addr.get("municipalite")
        return f"{street}, {muni}".strip(", ")
    return fr_text(display) or "Adresse sur demande"


def street_short(detail: dict, listing: dict) -> str:
    addr = detail.get("address") or {}
    if isinstance(addr, dict):
        civ = addr.get("noCiviqueDebut") or ""
        rue = addr.get("nomRueComplet") or ""
        apt = addr.get("appartement") or ""
        street = f"{civ} {rue}".strip()
        if apt:
            street = f"{street}, app. {apt}"
        if street:
            return street
    title = listing.get("title") or ""
    if "," in title:
        return title.split(",")[0].strip()
    if "\u2014" in title:
        return title.split("\u2014")[0].strip()
    return title


def description_text(detail: dict, listing: dict) -> str:
    content = detail.get("content") or {}
    desc = ""
    if isinstance(content, dict):
        desc = fr_text(content.get("description"))
        if not desc:
            desc = fr_text((content.get("addenda") or {}))
    if not desc:
        kind = fr_text(detail.get("property_kind"), "Propriété")
        addr = address_display(detail)
        verb = "à louer" if detail.get("is_rental") else "à vendre"
        desc = (
            f"{kind} {verb} : {addr}. "
            f"Inscrite par Pierre-Olivier Chiasson, courtier immobilier RE/MAX. "
            f"ULS {listing['uls']}. Contactez-nous pour une visite ou plus de détails."
        )
    return desc


def summary_stats(detail: dict) -> list[tuple[str, str]]:
    stats: list[tuple[str, str]] = []
    rooms = detail.get("nb_of_rooms")
    if rooms:
        stats.append((str(rooms), "Nb de pièces"))
    beds = detail.get("nb_of_bedrooms")
    if beds:
        label = "Chambre" if beds == 1 else "Chambres"
        stats.append((str(beds), label))
    baths = detail.get("nb_of_bathrooms")
    if baths:
        label = "Salle de bain" if baths == 1 else "Salles de bain"
        stats.append((str(baths), label))
    hab = detail.get("superficie_habitable")
    hab_fr = fr_text(hab)
    if hab_fr:
        stats.append((hab_fr, "Superficie habitable"))
    terrain = detail.get("superficie_terrain")
    if isinstance(terrain, dict):
        tip = terrain.get("tooltip_fr") or fr_text(terrain)
        if tip:
            stats.append((tip, "Superficie terrain"))
    year = (detail.get("date_construction") or {}).get("annee_construction")
    if year:
        stats.append((str(year), "Année"))
    return stats[:4]


def caracteristiques_items(detail: dict) -> list[tuple[str, str]]:
    items: list[tuple[str, str]] = []
    kind = fr_text(detail.get("property_kind"))
    ptype = fr_text(detail.get("property_type"))
    cat = fr_text(detail.get("category"))
    if kind:
        items.append(("Genre de propriété", kind))
    if ptype:
        items.append(("Type", ptype))
    if cat:
        items.append(("Catégorie", cat))
    year = (detail.get("date_construction") or {}).get("annee_construction")
    if year:
        items.append(("Année de construction", str(year)))
    if detail.get("dimensions_batiment"):
        items.append(("Dimensions du bâtiment", detail["dimensions_batiment"]))
    hab = fr_text(detail.get("superficie_habitable"))
    if hab:
        items.append(("Superficie habitable", hab))
    if detail.get("dimensions_terrain"):
        items.append(("Dimensions du terrain", detail["dimensions_terrain"]))
    terrain = detail.get("superficie_terrain")
    if isinstance(terrain, dict):
        tip = terrain.get("tooltip_fr") or fr_text(terrain)
        if tip:
            items.append(("Superficie du terrain", tip))
    beds = detail.get("nb_of_bedrooms")
    if beds:
        above = detail.get("nb_of_bedrooms_above")
        bas = detail.get("nb_of_bedrooms_basement")
        extra = ""
        if above or bas:
            parts = []
            if above:
                parts.append(f"{above} hors sol")
            if bas:
                parts.append(f"{bas} sous-sol")
            extra = f" ({', '.join(parts)})"
        items.append(("Chambres", f"{beds}{extra}"))
    baths = detail.get("nb_of_bathrooms")
    if baths:
        powder = detail.get("nb_of_powder_rooms") or 0
        val = str(baths)
        if powder:
            val += f" + {powder} salle(s) d'eau"
        items.append(("Salles de bain", val))
    if detail.get("is_without_warranty"):
        info = fr_text(detail.get("is_without_warranty_info"))
        items.append(("Garantie légale", info or "Exclusion(s): voir courtier"))
    return items


def fetch_detail(session: requests.Session, uls: str) -> dict:
    url = f"{REMAX_API}inscriptions/{uls}"
    resp = session.get(url, timeout=60)
    if resp.status_code == 404:
        centris_detail = detail_for_uls(session, uls)
        if centris_detail:
            print(f"  ULS {uls} absent from RE/MAX API; using the Centris listing page")
            return centris_detail
    resp.raise_for_status()
    return resp.json()


def allocate_street_slug(
    street: str,
    city: str,
    sector: str,
    uls: str,
    detail: dict,
    reserved: dict[str, str],
) -> str:
    """Keep a second inscription at the same civic address on its own URL.

    The house stays on the plain slug. A lot (or any later inscription) receives
    a type suffix, then the Centris number if that suffix is also taken.
    """

    def free(slug: str) -> bool:
        listing = {
            "country": "ca",
            "province": "qc",
            "city": city,
            "sector": sector,
            "street": slug,
        }
        owner = reserved.get(public_path(listing))
        return owner is None or owner == str(uls)

    if free(street):
        return street
    kind = fold_name(listing_kind(detail))
    if "terrain" in kind:
        suffix = "terrain"
    elif "maison" in kind:
        suffix = "maison"
    else:
        suffix = slugify(kind) or "fiche"
    candidate = f"{street}-{suffix}"
    if free(candidate):
        print(f"  distinct slug for ULS {uls}: {candidate} (shared civic address)")
        return candidate
    fallback = f"{street}-{uls}"
    print(f"  distinct slug for ULS {uls}: {fallback} (shared civic address)")
    return fallback


def registry_entry_from_detail(
    uls: str,
    detail: dict,
    reserved: dict[str, str] | None = None,
) -> dict:
    addr = detail.get("address") or {}
    city, sector = city_and_sector_from_address(addr if isinstance(addr, dict) else {})
    street = street_slug_from_address(addr if isinstance(addr, dict) else {})
    if reserved is not None:
        street = allocate_street_slug(street, city, sector, str(uls), detail, reserved)
    kind = listing_kind(detail)
    verb = "à louer" if detail.get("is_rental") else "à vendre"
    short = street_short(detail, {"title": "", "uls": uls})
    city_label = municipality_label(detail, {"city": city})
    title = f"{short}, {city_label}" if short else f"ULS {uls}"
    share = f"{kind} {verb} à {city_label} : {short}".strip(" :")
    legacy = f"prop-{street}-{city}-{uls}.html"
    return {
        "uls": str(uls),
        "country": "ca",
        "province": "qc",
        "city": city,
        "sector": sector,
        "street": street,
        "title": title,
        "shareTitle": share,
        "legacyFile": legacy,
        "fallbackImage": f"{uls}.jpg",
    }


def fetch_broker_uls(session: requests.Session, broker_idagent: int) -> list[str]:
    uls_list: list[str] = []
    page = 1
    while True:
        resp = session.get(
            f"{REMAX_API}inscriptions/search",
            params={"BrokerId": broker_idagent, "Sold": 0, "PageSize": 100, "Page": page},
            timeout=60,
        )
        resp.raise_for_status()
        payload = resp.json()
        batch = payload.get("data") or []
        for item in batch:
            uls = str(item.get("no_inscription") or "")
            if uls:
                uls_list.append(uls)
        meta = payload.get("meta") or {}
        last_page = meta.get("last_page") or page
        if page >= last_page or not batch:
            break
        page += 1
    return uls_list


def fetch_live_uls(session: requests.Session, broker_idagent: int = DEFAULT_BROKER_IDAGENT) -> list[str]:
    """Active ULS for one broker. Prefer fetch_team_uls for the daily inventory."""
    return fetch_broker_uls(session, broker_idagent)


def fetch_team_uls(session: requests.Session) -> tuple[list[str], bool]:
    """Union of active ULS for every team broker.

    The boolean is False when at least one broker query failed. Callers must
    not drop listings in that case: a partial inventory is not a sold list.
    """
    ordered: list[str] = []
    seen: set[str] = set()
    complete = True
    for broker in TEAM_BROKERS:
        try:
            found = fetch_broker_uls(session, int(broker["idagent"]))
        except requests.RequestException as exc:
            complete = False
            print(
                f"WARN: RE/MAX inventory for {broker['name']} "
                f"({broker['idagent']}) failed: {exc}"
            )
            continue
        print(f"  {broker['slug']}: {len(found)} active listing(s)")
        for uls in found:
            if uls not in seen:
                seen.add(uls)
                ordered.append(uls)
    return ordered, complete


def sync_registry_to_live(session: requests.Session, registry: dict) -> list[str]:
    """Add missing live ULS to the registry; drop sold ones. Returns newly added ULS."""
    live_uls, complete = fetch_team_uls(session)
    protected, pins_ok = protected_jobs(session)
    if not pins_ok:
        complete = False
    for uls in protected:
        if uls not in live_uls:
            print(f"keeping Centris-only ULS {uls} (absent from the RE/MAX broker feeds)")
            live_uls.append(uls)
    live_set = set(live_uls)
    existing = {str(item["uls"]): item for item in registry.get("listings", [])}
    added: list[str] = []

    def _append_new(target: list[dict]) -> None:
        known = {str(item["uls"]) for item in target}
        reserved = {public_path(item): str(item["uls"]) for item in target}
        for uls in live_uls:
            if uls in known:
                continue
            print(f"adding new listing ULS {uls} to registry…")
            detail = fetch_detail(session, uls)
            entry = registry_entry_from_detail(uls, detail, reserved)
            target.append(entry)
            reserved[public_path(entry)] = uls
            known.add(uls)
            added.append(uls)

    if complete:
        kept = [existing[u] for u in live_uls if u in existing]
        _append_new(kept)
        removed = sorted(set(existing) - live_set)
        for uls in removed:
            print(f"removing sold/inactive ULS {uls} from registry…")
    else:
        print("inventory incomplete; not removing listings absent from this run")
        kept = list(registry.get("listings") or [])
        _append_new(kept)
        removed = []

    registry["listings"] = kept
    path = ROOT / "data" / "properties.json"
    path.write_text(json.dumps(registry, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"registry now has {len(kept)} listings ({len(added)} added, {len(removed)} removed)")
    return added


def team_broker_card(raw: dict) -> dict:
    """One courtier card. Team members keep the title published on the site."""
    member = str(raw.get("member") or raw.get("no_membre") or "").strip()
    known = TEAM_BY_MEMBER.get(member) or {}
    role = raw.get("role")
    api_job = ""
    if isinstance(role, dict):
        api_job = (role.get("fr") or "").strip()
    elif raw.get("job"):
        api_job = str(raw.get("job")).strip()
    name = known.get("name") or (raw.get("name") or "")
    return {
        "member": member,
        "name": name,
        "job": known.get("job") or api_job,
        "phone": known.get("phone") or raw.get("phone") or raw.get("cell") or "",
        "profile": known.get("profile") or raw.get("profile") or "",
    }


def brokers_for_page(detail: dict) -> list[dict]:
    """Inscripteurs, once each. RE/MAX `brokers` and Centris `listing_brokers`."""
    source = detail.get("listing_brokers") or detail.get("brokers") or []
    cards: list[dict] = []
    seen: set[str] = set()
    for raw in source:
        if not isinstance(raw, dict):
            continue
        card = team_broker_card(raw)
        key = card["member"] or card["name"].casefold()
        if not key or key in seen:
            continue
        seen.add(key)
        if card["name"]:
            cards.append(card)
    if cards:
        return cards
    return [
        {
            "name": "Pierre-Olivier Chiasson",
            "job": "Courtier immobilier résidentiel et commercial",
            "profile": "/pierre-olivier.html",
            "phone": "819-919-4631",
        }
    ]


def render_broker_cards(detail: dict) -> str:
    """Courtier cards. Co-listed courtiers appear once, with their site title."""
    brokers = brokers_for_page(detail)
    chunks: list[str] = []
    for broker in brokers:
        phone = (broker.get("phone") or "").strip()
        tel = re.sub(r"\D", "", phone)
        name = html_escape(broker.get("name") or "")
        job = html_escape(broker.get("job") or "")
        profile = broker.get("profile") or ""
        if profile:
            name_html = (
                f'<a href="{html_escape(profile, quote=True)}" '
                f'class="font-semibold text-gray-900 hover:text-brand-red">{name}</a>'
            )
        else:
            name_html = f'<span class="font-semibold text-gray-900">{name}</span>'
        phone_html = ""
        if phone and tel:
            phone_html = (
                f'<a href="tel:{tel}" class="mt-3 inline-flex items-center justify-center '
                f'w-full bg-brand-navy text-white font-semibold py-2 rounded-lg '
                f'hover:bg-brand-red transition-colors text-sm">{html_escape(phone)}</a>'
            )
        chunks.append(
            "              <div class=\"bg-gray-50 border border-gray-200 rounded-xl p-4\">\n"
            f"                {name_html}\n"
            f"                <div class=\"text-sm text-gray-600 mt-1\">{job}</div>\n"
            f"                <div class=\"text-sm text-gray-600 mt-1\">{AGENCY_NAME}</div>\n"
            f"                {phone_html}\n"
            "              </div>"
        )
    return "\n".join(chunks)


def render_detail_page(listing: dict, detail: dict) -> str:
    path = public_path(listing)
    canonical = canonical_url(listing)
    og = f"{BASE_URL}/src/assets/images/proprietes/{listing['uls']}/og-share.jpg"
    fallback = listing["fallbackImage"]
    kind = listing_kind(detail)
    verb = "à louer" if detail.get("is_rental") else "à vendre"
    headline = f"{kind} {verb}"
    addr = address_display(detail)
    city = municipality_label(detail, listing)
    street_addr = street_short(detail, listing)
    share_title = f"{headline} à {city} : {street_addr}" if street_addr else f"{headline} à {city}"
    page_title = build_page_title(share_title, headline, city)
    desc = description_text(detail, listing)
    meta_desc = desc[:155].rsplit(" ", 1)[0] + "…" if len(desc) > 160 else desc
    meta_attr = meta_desc.replace('"', "&quot;")
    desc_html = html_escape(desc, quote=False)
    badge, badge_cls = badge_for(detail)
    price_html = format_price_html(detail)
    # For detail H1 price block, use larger styling for rentals
    if detail.get("is_rental"):
        m = re.match(r"([\d\s]+)", format_price_plain(detail))
        amount = m.group(1).strip() if m else ""
        price_block = (
            f'<div class="text-brand-red font-bold text-3xl">{amount} $ '
            f'<span class="text-lg font-semibold text-gray-600">/mois</span></div>'
        )
    else:
        price_block = f'<div class="text-brand-red font-bold text-3xl">{format_price_html(detail)}</div>'

    stats = summary_stats(detail)
    stats_html = ""
    if stats:
        cells = []
        for val, label in stats:
            wide = " class=\"stat-long\"" if len(val) >= 12 else ""
            cells.append(
                f'<div{wide}><div class="text-2xl font-bold text-brand-navy">{val}</div>'
                f'<div class="text-sm text-gray-500">{label}</div></div>'
            )
        stats_html = f"""
        <div class="lg:col-span-1">
          <div class="bg-gray-50 border border-gray-200 rounded-2xl p-5">
            <div class="text-sm font-medium text-gray-700 mb-3">Résumé</div>
            <div class="grid grid-cols-2 gap-4">
              {"".join(cells)}
            </div>
          </div>
        </div>"""

    chars = caracteristiques_items(detail)
    char_cells = []
    for label, value in chars:
        span = " md:col-span-2" if len(value) > 60 else ""
        char_cells.append(
            f'<div class="bg-gray-50 border border-gray-200 rounded-xl p-4{span}">'
            f'<span class="font-semibold">{label} :</span> {value}</div>'
        )
    chars_section = ""
    if char_cells:
        chars_section = f"""
          <section class="bg-white border border-gray-200 rounded-2xl p-8">
            <h2 class="font-heading text-2xl font-bold text-brand-navy mb-6">Caractéristiques</h2>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-gray-700">
              {"".join(char_cells)}
            </div>
          </section>"""

    sector = sector_label(listing["sector"])
    cta_label = "cette location" if detail.get("is_rental") else "cette propriété"
    offer_price = numeric_price(detail)
    offer_extra = ""
    if detail.get("is_rental"):
        offer_extra = """,
        "priceSpecification": {
          "@type": "UnitPriceSpecification",
          "price": "%s",
          "priceCurrency": "CAD",
          "unitCode": "MON"
        }""" % offer_price

    photo_urls = []
    manifest_path = ROOT / "src/assets/images/proprietes" / listing["uls"] / "manifest.json"
    if manifest_path.exists():
        try:
            photos = json.loads(manifest_path.read_text(encoding="utf-8")).get("photos") or []
        except json.JSONDecodeError:
            photos = []
        for name in photos[:5]:
            photo_urls.append(f"{BASE_URL}/src/assets/images/proprietes/{listing['uls']}/{name}")
    if not photo_urls:
        photo_urls.append(f"{BASE_URL}/src/assets/images/proprietes/{fallback}")
    main_file = ROOT / "src/assets/images/proprietes" / fallback
    if photo_urls and manifest_path.exists():
        first_photo = ROOT / "src/assets/images/proprietes" / listing["uls"] / Path(photo_urls[0]).name
        if first_photo.exists():
            main_file = first_photo
    dims = image_dimensions(main_file) or (1200, 800)
    img_w, img_h = dims
    city_slug = listing["city"]
    region_href = f"/regions/{city_slug}.html"
    region_exists = (ROOT / "regions" / f"{city_slug}.html").exists()
    crumbs = [
        {"@type": "ListItem", "position": 1, "name": "Accueil", "item": f"{BASE_URL}/"},
        {"@type": "ListItem", "position": 2, "name": "Propriétés", "item": f"{BASE_URL}/proprietes.html"},
    ]
    if region_exists:
        crumbs.append(
            {
                "@type": "ListItem",
                "position": 3,
                "name": city,
                "item": f"{BASE_URL}{region_href}",
            }
        )
    crumbs.append(
        {
            "@type": "ListItem",
            "position": len(crumbs) + 1,
            "name": share_title,
            "item": canonical,
        }
    )
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "RealEstateListing",
                "name": share_title,
                "description": meta_desc,
                "url": canonical,
                "image": photo_urls,
                "identifier": listing["uls"],
                "about": {
                    "@type": "Place",
                    "name": street_addr,
                    "address": {
                        "@type": "PostalAddress",
                        "streetAddress": street_addr,
                        "addressLocality": city,
                        "addressRegion": "QC",
                        "addressCountry": "CA",
                    },
                },
                "offers": {
                    "@type": "Offer",
                    "price": offer_price,
                    "priceCurrency": "CAD",
                    "availability": "https://schema.org/InStock",
                    "url": canonical,
                    "offeredBy": {"@id": f"{BASE_URL}/pierre-olivier.html#person"},
                },
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": crumbs,
            },
        ],
    }
    # inject rental priceSpecification into JSON via string replace after dumps is messy;
    # build offers manually in the dumped JSON instead.
    if detail.get("is_rental"):
        ld["@graph"][0]["offers"]["priceSpecification"] = {
            "@type": "UnitPriceSpecification",
            "price": offer_price,
            "priceCurrency": "CAD",
            "unitCode": "MON",
        }

    ld_json = json.dumps(ld, ensure_ascii=False, indent=2)
    brokers_html = render_broker_cards(detail)
    share_attr = html_escape(share_title, quote=True)
    addr_html = html_escape(addr, quote=False)
    street_html = html_escape(street_addr, quote=False)

    html = f"""<!DOCTYPE html>
<html lang="fr-CA" class="scroll-smooth">
<head>
    <link rel="icon" type="image/svg+xml" href="/src/assets/favicon.svg">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-VBQPR5ZNV0"></script>
<script src="/src/assets/js/ga.js"></script>
<script src="/src/assets/js/consent-pixel.js"></script>

  <title>{page_title}</title>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no">
  <meta name="description" content="{meta_attr}">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    <meta name="author" content="Équipe Chiasson de Francesco">
    <link rel="canonical" href="{canonical}">
    <meta property="og:type" content="website">
    <meta property="og:url" content="{canonical}">
    <meta property="og:site_name" content="Chiasson de Francesco">
    <meta property="og:title" content="{page_title}">
    <meta property="og:description" content="{meta_attr}">
    <meta property="og:image" content="{og}">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:type" content="image/jpeg">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{page_title}">
    <meta name="twitter:description" content="{meta_attr}">
    <meta name="twitter:image" content="{og}">
    <meta property="og:locale" content="fr_CA">

  <link rel="preconnect" href="https://fonts.gstatic.com">
  <link rel="stylesheet" href="https://fonts.googleapis.com/css?family=Inter:400,500,600,700|Playfair+Display:600,700&amp;display=swap">
  <link rel="stylesheet" href="/public/css/site.min.css">
  <link rel="stylesheet" href="/src/assets/cdf-marque.css">
  <link rel="stylesheet" href="/src/assets/cdf-layout.css">

<script type="application/ld+json">
{ld_json}
</script>
</head>

<body class="antialiased bg-gray-50 text-gray-900 font-body flex flex-col min-h-screen">

  <nav class="py-4 px-6 fixed w-full top-0 z-50 bg-brand-navy shadow-md">
    <div class="relative max-w-7xl mx-auto flex items-center justify-between">
      <a href="/index.html"><span class="cdf-lockup"><img class="cdf-lockup-team" src="/src/assets/logocdf.svg" alt="Équipe Chiasson De Francesco, courtiers immobiliers" width="140" height="68"><span class="cdf-lockup-rule" aria-hidden="true"></span><img class="cdf-lockup-agency" src="/assets-v2/logo-remax-dabord-creme-280.webp" srcset="/assets-v2/logo-remax-dabord-creme-280.webp 280w, /assets-v2/logo-remax-dabord-creme-400.webp 400w" sizes="64px" alt="RE/MAX D'ABORD, agence immobilière" width="280" height="132"></span></a>
      <div class="hidden md:flex items-center gap-10">
        <a href="/index.html" class="text-white hover:text-brand-red transition-colors font-medium">Accueil</a>
        <a href="/index.html#about" class="text-white hover:text-brand-red transition-colors font-medium">Équipe</a>
        <a href="/proprietes.html" class="text-brand-red font-bold transition-colors">Propriétés</a>
        <a href="/blog.html" class="text-white hover:text-brand-red transition-colors font-medium">Blogue</a>
        <a href="/index.html#contact" class="text-white hover:text-brand-red transition-colors font-medium">Contact</a>
      </div>
      <button id="mobile-menu-btn" class="md:hidden text-white focus:outline-none">
        <svg xmlns="http://www.w3.org/2000/svg" class="h-7 w-7" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16" /></svg>
      </button>
    </div>
    <div id="mobile-menu" class="hidden md:hidden relative bg-brand-navy px-6 py-6 space-y-4 border-t border-white/10 mt-4">
      <a href="/index.html" class="block text-white hover:text-brand-red font-medium">Accueil</a>
      <a href="/index.html#about" class="block text-white hover:text-brand-red font-medium">Équipe</a>
      <a href="/proprietes.html" class="block text-brand-red font-bold">Propriétés</a>
      <a href="/blog.html" class="block text-white hover:text-brand-red font-medium">Blogue</a>
      <a href="/index.html#contact" class="block text-white hover:text-brand-red font-medium">Contact</a>
    </div>
  </nav>

  <header class="pt-32 pb-10 bg-white border-b border-gray-200">
    <div class="max-w-7xl mx-auto px-6">
      <nav class="text-sm text-gray-500 mb-4" aria-label="Fil d'Ariane">
        <a href="/" class="hover:text-brand-red">Accueil</a>
        <span class="mx-1">/</span>
        <a href="/proprietes.html" class="hover:text-brand-red">Propriétés</a>
        <span class="mx-1">/</span>
        {f'<a href="{region_href}" class="hover:text-brand-red">{city}</a><span class="mx-1">/</span>' if region_exists else ''}
        <span class="text-gray-700">{headline} à {city}</span>
      </nav>
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-8 items-start">
        <div class="lg:col-span-2">
          <span class="inline-block {badge_cls} text-white text-xs font-bold uppercase tracking-wider px-3 py-1 rounded-full mb-3">{badge}</span>
          <h1 class="font-heading text-4xl md:text-5xl font-bold text-brand-navy leading-tight">{headline} à {city}</h1>
          <p class="text-gray-600 mt-3 text-lg">{addr_html}</p>
          <div class="mt-5 flex items-center gap-4 flex-wrap">
            {price_block}
            <div class="text-sm text-gray-500"><span class="font-semibold text-gray-700">ULS</span> : {listing['uls']}</div>
          </div>
        </div>
        {stats_html}
      </div>
    </div>
  </header>

  <main class="flex-grow py-12">
    <div class="max-w-7xl mx-auto px-6">
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-10">
        <div class="lg:col-span-2 space-y-10">

          <section class="property-media bg-white border border-gray-200 rounded-2xl overflow-hidden"
            data-uls="{listing['uls']}"
            data-share-title="{share_attr}"
            data-share-url="{canonical}"
            data-share-image="{og}"
            data-fallback-image="/src/assets/images/proprietes/{fallback}"
            data-photo-label="{headline} au {street_html}, {city}">
            <div class="property-gallery">
              <div class="relative bg-gray-100 group">
                <img id="property-gallery-main" src="/src/assets/images/proprietes/{fallback}" alt="{headline} au {street_html}, {city}, photo 1" width="{img_w}" height="{img_h}" fetchpriority="high" class="w-full h-[280px] sm:h-[380px] md:h-[520px] object-cover transition-opacity duration-300">
                <button type="button" id="property-gallery-prev" class="absolute left-3 top-1/2 -translate-y-1/2 rounded-full bg-white/90 p-2 shadow-md hover:bg-white" aria-label="Photo précédente">
                  <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 text-brand-navy" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7"/></svg>
                </button>
                <button type="button" id="property-gallery-next" class="absolute right-3 top-1/2 -translate-y-1/2 rounded-full bg-white/90 p-2 shadow-md hover:bg-white" aria-label="Photo suivante">
                  <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 text-brand-navy" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
                </button>
                <span id="property-gallery-counter" class="absolute bottom-3 right-3 rounded-full bg-black/60 px-3 py-1 text-xs font-medium text-white">1 / 1</span>
              </div>
              <div id="property-gallery-thumbs" class="grid grid-cols-4 sm:grid-cols-6 md:grid-cols-8 gap-2 p-4 max-h-52 overflow-y-auto bg-white"></div>
            </div>
            <div class="border-t border-gray-200 px-4 py-3 bg-gray-50">
              <p class="text-sm font-medium text-gray-700 mb-2">Partager cette propriété</p>
              <div id="property-share-buttons" class="flex flex-wrap gap-2"></div>
            </div>
          </section>

          <section class="bg-white border border-gray-200 rounded-2xl p-8">
            <h2 class="font-heading text-2xl font-bold text-brand-navy mb-4">Description</h2>
            <p class="text-gray-600 leading-relaxed text-lg">
              {desc_html}
            </p>
          </section>
{sector_block(city_slug, city)}
{chars_section}

        </div>

        <aside class="space-y-6">
          <section class="bg-white border border-gray-200 rounded-2xl p-7">
            <h2 class="font-heading text-xl font-bold text-brand-navy mb-4">Courtier(s)</h2>
            <div class="space-y-5">
{brokers_html}
            </div>
          </section>
          <section class="bg-white border border-gray-200 rounded-2xl p-7">
            <h2 class="font-heading text-xl font-bold text-brand-navy mb-3">Intéressé par {cta_label}?</h2>
            <p class="text-gray-600 text-sm leading-relaxed mb-5">Contactez-nous pour planifier une visite ou obtenir plus d'informations.</p>
            <a href="/index.html#contact" class="inline-flex items-center justify-center w-full bg-brand-red text-white font-semibold py-3 rounded-lg hover:bg-brand-navy transition-colors text-sm">Nous contacter</a>
          </section>
        </aside>
      </div>
    </div>
  </main>

  <div class="relative z-50 -mt-2">
    <footer id="footer" class="bg-[#232323] text-gray-400 py-16 border-t-4 border-brand-red font-body">
      <div class="max-w-7xl mx-auto px-6">
        <div class="cdf-fbrand cdf-fbrand--center"><div class="cdf-fbrand-logos"><img class="cdf-fbrand-team" src="/src/assets/logocdf.svg" alt="Équipe Chiasson De Francesco, courtiers immobiliers" width="140" height="68" loading="lazy"><span class="cdf-fbrand-rule" aria-hidden="true"></span><img class="cdf-fbrand-agency" src="/assets-v2/logo-remax-dabord-creme-280.webp" alt="RE/MAX D'ABORD, agence immobilière" width="280" height="132" loading="lazy"></div><p class="cdf-fbrand-legal">{AGENCY_NAME}</p></div>
        <div class="flex flex-wrap justify-center gap-x-4 gap-y-2 text-xs mb-6 text-gray-500">
          <a href="https://immobiliermaison.com/" target="_blank" rel="noopener noreferrer" class="hover:text-brand-red transition-colors">immobiliermaison.com</a>
          <a href="https://vendremamaisonsherbrooke.com/" target="_blank" rel="noopener noreferrer" class="hover:text-brand-red transition-colors">vendremamaisonsherbrooke.com</a>
          <a href="https://vendremamaisonestrie.com/" target="_blank" rel="noopener noreferrer" class="hover:text-brand-red transition-colors">vendremamaisonestrie.com</a>
          <a href="https://vendremonplex.com/" target="_blank" rel="noopener noreferrer" class="hover:text-brand-red transition-colors">vendremonplex.com</a>
          <a href="https://realestatesherbrooke.com/" target="_blank" rel="noopener noreferrer" class="hover:text-brand-red transition-colors">realestatesherbrooke.com</a>
        </div>
        <div class="border-t border-white/10 pt-8 text-center text-xs text-gray-500">
          <p>&copy; 2026 Équipe Chiasson De Francesco. Tous droits réservés.</p>
          <p class="mt-3 flex flex-wrap justify-center gap-x-4 gap-y-2">
            <a href="/regions-desservies.html" class="hover:text-white transition-colors">Régions desservies</a>
            <a href="/confidentialite.html" class="hover:text-white transition-colors">Politique de confidentialité</a>
          </p>
        </div>
      </div>
    </footer>
  </div>
  <script>
    const btn = document.getElementById('mobile-menu-btn');
    const menu = document.getElementById('mobile-menu');
    if (btn && menu) btn.addEventListener('click', () => menu.classList.toggle('hidden'));
  </script>

  <script src="/src/assets/js/property-gallery.js" defer></script>
  <script src="/src/assets/js/property-share.js" defer></script>
</body>
</html>
"""
    return absolutize_internal_attrs(html)


def card_html(listing: dict, detail: dict) -> str:
    badge, badge_cls = badge_for(detail)
    kind = fr_text(detail.get("property_kind"), "Propriété")
    verb = "à louer" if detail.get("is_rental") else "à vendre"
    street = street_short(detail, listing)
    addr = detail.get("address") or {}
    muni = ""
    if isinstance(addr, dict):
        muni = addr.get("municipalite") or ""
    # shorten municipality for card subtitle
    raw_title = listing.get("title", "")
    if "," in raw_title:
        subtitle = muni or raw_title.split(",")[-1].strip()
    elif "\u2014" in raw_title:
        subtitle = muni or raw_title.split("\u2014")[-1].strip()
    else:
        subtitle = muni or raw_title
    cat = fr_text(detail.get("category"))
    if cat and cat not in subtitle:
        subtitle = f"{subtitle} · {cat}" if subtitle else cat

    beds = detail.get("nb_of_bedrooms")
    baths = detail.get("nb_of_bathrooms")
    stats = ""
    if beds or baths:
        parts = []
        if beds:
            parts.append(
                f'<span class="flex items-center gap-1" title="Chambres">{BED_SVG} {beds}</span>'
            )
        if baths:
            parts.append(
                f'<span class="flex items-center gap-1" title="Salles de bain">{BATH_SVG} {baths}</span>'
            )
        stats = (
            '<div class="flex items-center gap-3 py-2 border-t border-gray-100 text-gray-600 text-sm">'
            + "".join(parts)
            + "</div>"
        )
        btn_pad = "pt-2"
    else:
        btn_pad = "pt-4"

    img = listing["fallbackImage"]
    path = public_path(listing)
    price = format_price_html(detail)
    alt = f"{kind} {street}".replace('"', "")
    webp = str(Path(img).with_suffix(".webp"))
    img_tag = (
        f'<img src="/src/assets/images/proprietes/{img}" alt="{alt}" '
        f'class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500" loading="lazy">'
    )
    if (ROOT / "src/assets/images/proprietes" / webp).exists():
        img_tag = (
            f'<picture><source type="image/webp" srcset="/src/assets/images/proprietes/{webp}">'
            f"{img_tag}</picture>"
        )

    return f"""
      <div class="bg-white rounded-2xl shadow-sm border border-gray-200 overflow-hidden hover:shadow-xl transition-all duration-300 group flex flex-col">
        <div class="relative h-56 overflow-hidden">
          {img_tag}
          <div class="absolute top-4 left-4 {badge_cls} text-white px-3 py-1 rounded-full text-xs font-bold uppercase tracking-wider shadow-sm">{badge}</div>
        </div>
        <div class="p-5 flex flex-col flex-grow cdf-listing-body">
          <div class="cdf-listing-id">
            <p class="cdf-listing-kind text-sm font-medium text-brand-navy">{kind} {verb}</p>
            <p class="font-heading font-bold text-brand-navy">{street}</p>
            <p class="text-gray-500 text-sm">{subtitle}</p>
          </div>
          {stats.replace('class="flex items-center gap-3 py-2 border-t border-gray-100 text-gray-600 text-sm"', 'class="cdf-listing-stats flex items-center gap-3 py-2 border-t border-gray-100 text-gray-600 text-sm"', 1) if stats else ""}
          <div class="cdf-listing-action">
            <p class="text-brand-red font-bold cdf-listing-price text-lg">{price}</p>
            <a href="{path}" class="bg-gray-50 hover:bg-brand-navy hover:text-white text-brand-navy font-semibold py-2.5 rounded-lg transition-colors text-sm px-3">Voir la fiche</a>
          </div>
        </div>
      </div>
"""


# Cities outside Estrie that must never appear on the Estrie or Sherbrooke
# grids, even if a region page is added later.
OUTSIDE_ESTRIE = {"montreal", "quebec", "saint-alexis-des-monts"}
SHERBROOKE_SLUGS = {
    "sherbrooke",
    "fleurimont",
    "lennoxville",
    "rock-forest",
    "mont-bellevue",
    "brompton",
    "jacques-cartier",
    "les-nations",
    "deauville",
    "saint-elie",
    "vieux-nord",
}
CATEGORY_RANK = {"Résidentiel": 0, "Multi-Plex": 1, "Commercial": 2, "Terrain": 3}
CATEGORY_HEADING = {
    "Résidentiel": "Maisons et condos",
    "Multi-Plex": "Plex et immeubles à revenus",
    "Commercial": "Commercial",
    "Terrain": "Terrains",
}
FEATURED_LIMIT = 6
# Active Estrie sales kept at the front of the homepage featured strip.
# Match by Centris number, then by street slug if that number is absent.
# A sold or removed inscription is skipped and the usual ranking fills the slot.
PINNED_FEATURED: tuple[dict[str, str], ...] = (
    {
        "uls": "9012008",
        "street": "441-chemin-north",
        "label": "441, chemin North, Austin",
    },
)
CARD_OPEN = (
    '<div class="bg-white rounded-2xl shadow-sm border border-gray-200 '
    'overflow-hidden hover:shadow-xl'
)


def is_estrie_city(slug: str) -> bool:
    if slug in OUTSIDE_ESTRIE:
        return False
    if (ROOT / "regions" / f"{slug}.html").exists():
        return True
    return False


def is_sherbrooke_city(slug: str) -> bool:
    return slug in SHERBROOKE_SLUGS


def city_heading(slug: str) -> str:
    if slug in CITY_DISPLAY:
        return CITY_DISPLAY[slug]
    if is_sherbrooke_city(slug):
        return "Sherbrooke"
    small = {"de", "des", "du", "la", "le", "les", "et", "d"}
    words = []
    for word in slug.split("-"):
        words.append(word if word in small and words else word.capitalize())
    return " ".join(words)


def fold_name(value: str) -> str:
    folded = unicodedata.normalize("NFD", value)
    return "".join(ch for ch in folded if unicodedata.category(ch) != "Mn").lower()


def parse_grid_cards(html: str) -> list[str]:
    cards: list[str] = []
    start = 0
    while True:
        index = html.find(CARD_OPEN, start)
        if index < 0:
            break
        depth = 0
        cursor = index
        end = None
        while cursor < len(html):
            if html.startswith("<div", cursor):
                depth += 1
                cursor = html.find(">", cursor)
                if cursor < 0:
                    break
                cursor += 1
                continue
            if html.startswith("</div>", cursor):
                depth -= 1
                cursor += 6
                if depth == 0:
                    end = cursor
                    break
                continue
            cursor += 1
        if end is None:
            break
        cards.append(html[index:end])
        start = end
    return cards


def _field(card: str, pattern: str, label: str) -> str:
    match = re.search(pattern, card, re.S)
    if not match:
        raise SystemExit(f"listing card is missing {label}")
    return match.group(1).strip()


def card_fields(card: str) -> dict:
    # PR #85 grouped card content and added cdf-listing-* classes. Price and
    # kind no longer use the old contiguous class strings the parser expected.
    return {
        "href": _field(card, r'<a href="([^"]+)"', "href"),
        "badge": _field(card, r'tracking-wider shadow-sm">([^<]+)</div>', "badge"),
        "img_src": _field(card, r'<img src="([^"]+)"', "image"),
        "img_alt": _field(card, r'<img src="[^"]+" alt="([^"]*)"', "image alt"),
        "price_html": _field(
            card,
            r'<p class="[^"]*(?:cdf-listing-price|text-brand-red font-bold text-lg)[^"]*">(.*?)</p>',
            "price",
        ),
        "kind": _field(
            card,
            r'<p class="[^"]*(?:cdf-listing-kind|text-sm font-medium text-brand-navy)[^"]*">([^<]*)</p>',
            "kind",
        ),
        "street": _field(card, r'font-heading font-bold text-brand-navy">([^<]*)</p>', "street"),
        "subtitle": _field(card, r'text-gray-500 text-sm">([^<]*)</p>', "subtitle"),
    }


def price_value(price_html: str) -> int:
    text = re.sub(r"<[^>]+>", "", price_html)
    digits = re.sub(r"[^\d]", "", text.split("+")[0])
    return int(digits) if digits else 0


def home_card_html(fields: dict) -> str:
    alt = fields["img_alt"].replace('"', "")
    return f"""<article class="card">
<figure>
<img alt="{alt}" loading="lazy" src="{fields["img_src"]}">
<span class="tag">{fields["badge"]}</span>
</figure>
<div class="b">
<p class="price">{fields["price_html"]}</p>
<h3>{fields["kind"]}</h3>
<p>{fields["street"]}</p>
<p class="city">{fields["subtitle"]}</p>
<a class="fiche" href="{fields["href"]}">Voir la fiche</a>
</div>
</article>"""


def count_line(total: int) -> str:
    if total == 0:
        message = (
            "Aucune propriété de notre équipe n'est affichée en ce moment. "
            "Dites-nous ce que vous cherchez : on fait la recherche avec vous."
        )
    elif total == 1:
        message = "1 propriété à vendre en ce moment"
    else:
        message = f"{total} propriétés à vendre en ce moment"
    return f'<p class="text-gray-700 font-medium mb-6">{message}</p>'


def card_section(title: str, cards: list[str]) -> str:
    body = "\n".join(cards)
    safe_title = html_escape(title)
    return f"""<section class="mb-10">
  <h3 class="font-heading text-2xl font-bold text-brand-navy mb-4">{safe_title}</h3>
  <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
{body}
  </div>
</section>"""


def replace_marked(path: Path, start: str, end: str, inner: str) -> None:
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pattern.search(text):
        raise SystemExit(f"markers {start} missing in {path.relative_to(ROOT)}")
    block = start + "\n" + inner.strip() + "\n" + end
    text = pattern.sub(lambda _match: block, text, count=1)
    path.write_text(text, encoding="utf-8")
    print(f"updated {path.relative_to(ROOT)}")


def annotate_cards(pairs: list[tuple[dict, str]]) -> list[dict]:
    items = []
    for listing, card in pairs:
        fields = card_fields(card)
        badge = fields["badge"]
        if badge == "Location":
            continue
        items.append(
            {
                "listing": listing,
                "card": card.strip(),
                "fields": fields,
                "badge": badge,
                "price": price_value(fields["price_html"]),
                "city": listing.get("city") or "",
            }
        )
    return items


def estrie_sales(items: list[dict]) -> list[dict]:
    return [item for item in items if is_estrie_city(item["city"])]


def sherbrooke_sales(items: list[dict]) -> list[dict]:
    return [item for item in items if is_sherbrooke_city(item["city"])]


def _featured_rank(item: dict) -> tuple:
    return (
        0 if is_sherbrooke_city(item["city"]) else 1,
        CATEGORY_RANK.get(item["badge"], 9),
        item["price"],
        item["fields"]["street"],
    )


def _pinned_featured_item(pool: list[dict], pin: dict[str, str]) -> dict | None:
    uls = (pin.get("uls") or "").strip()
    if uls:
        for item in pool:
            if str(item["listing"].get("uls") or "") == uls:
                return item
    street = (pin.get("street") or "").strip()
    if not street:
        return None
    matches = [item for item in pool if item["listing"].get("street") == street]
    if len(matches) == 1:
        return matches[0]
    return None


def featured_sales(items: list[dict]) -> list[dict]:
    pool = estrie_sales(items)
    chosen: list[dict] = []
    used: set[str] = set()
    for pin in PINNED_FEATURED:
        item = _pinned_featured_item(pool, pin)
        if item is None:
            label = pin.get("label") or pin.get("uls") or pin.get("street") or "pin"
            print(f"featured pin inactive, skipping {label}")
            continue
        uls = str(item["listing"].get("uls") or "")
        if uls in used:
            continue
        chosen.append(item)
        used.add(uls)
    rest = [item for item in pool if str(item["listing"].get("uls") or "") not in used]
    rest.sort(key=_featured_rank)
    return (chosen + rest)[:FEATURED_LIMIT]


def render_featured(items: list[dict]) -> str:
    chosen = featured_sales(items)
    if not chosen:
        return ""
    cards = "\n".join(home_card_html(item["fields"]) for item in chosen)
    return f'<div class="cards">\n{cards}\n</div>'


def render_sherbrooke_grid(items: list[dict]) -> str:
    chosen = sherbrooke_sales(items)
    parts = [count_line(len(chosen))]
    grouped: dict[str, list[dict]] = {}
    for item in chosen:
        grouped.setdefault(item["badge"], []).append(item)
    for badge in sorted(grouped, key=lambda name: (CATEGORY_RANK.get(name, 9), name)):
        group = sorted(grouped[badge], key=lambda item: (item["price"], item["fields"]["street"]))
        parts.append(
            card_section(
                CATEGORY_HEADING.get(badge, badge),
                [item["card"] for item in group],
            )
        )
    return "\n".join(parts)


def render_estrie_grid(items: list[dict]) -> str:
    chosen = estrie_sales(items)
    parts = [count_line(len(chosen))]
    grouped: dict[str, list[dict]] = {}
    for item in chosen:
        # Borough slugs (Lennoxville, Fleurimont, …) stay under Sherbrooke.
        key = "sherbrooke" if is_sherbrooke_city(item["city"]) else item["city"]
        grouped.setdefault(key, []).append(item)

    def sort_city(slug: str) -> tuple:
        label = city_heading(slug)
        return (0 if slug == "sherbrooke" else 1, fold_name(label), slug)

    for slug in sorted(grouped, key=sort_city):
        group = sorted(
            grouped[slug],
            key=lambda item: (
                CATEGORY_RANK.get(item["badge"], 9),
                item["price"],
                item["fields"]["street"],
            ),
        )
        parts.append(card_section(city_heading(slug), [item["card"] for item in group]))
    return "\n".join(parts)


def guard_excluded(estrie_html: str, sherbrooke_html: str, featured_html: str) -> None:
    banned = ("saint-alexis", "st-urbain", "montréal", "montreal")
    for label, html in (
        ("estrie", estrie_html),
        ("sherbrooke", sherbrooke_html),
        ("featured", featured_html),
    ):
        folded = fold_name(html)
        for token in banned:
            if fold_name(token) in folded:
                raise SystemExit(f"{label} grid contains an excluded listing ({token})")
    for token in ("coaticook", "magog", "cookshire", "windsor"):
        if token in fold_name(sherbrooke_html):
            raise SystemExit(f"sherbrooke grid contains a non-Sherbrooke listing ({token})")


def rebuild_listing_surfaces(pairs: list[tuple[dict, str]]) -> None:
    items = annotate_cards(pairs)
    featured = render_featured(items)
    sherbrooke = render_sherbrooke_grid(items)
    estrie = render_estrie_grid(items)
    guard_excluded(estrie, sherbrooke, featured)
    replace_marked(ROOT / "index.html", "<!-- FEATURED:START -->", "<!-- FEATURED:END -->", featured)
    replace_marked(
        ROOT / "maisons-a-vendre" / "sherbrooke.html",
        "<!-- LISTINGS:START -->",
        "<!-- LISTINGS:END -->",
        sherbrooke,
    )
    replace_marked(
        ROOT / "maisons-a-vendre" / "estrie.html",
        "<!-- LISTINGS:START -->",
        "<!-- LISTINGS:END -->",
        estrie,
    )
    print(
        "listing surfaces: "
        f"{len(featured_sales(items))} featured, "
        f"{len(sherbrooke_sales(items))} sherbrooke, "
        f"{len(estrie_sales(items))} estrie "
        f"({len(items)} sales, rentals excluded)"
    )


def load_rendered_cards_from_proprietes() -> list[tuple[dict, str]]:
    registry = json.loads((ROOT / "data" / "properties.json").read_text(encoding="utf-8"))
    by_path = {public_path(listing): listing for listing in registry["listings"]}
    text = (ROOT / "proprietes.html").read_text(encoding="utf-8")
    pairs: list[tuple[dict, str]] = []
    for card in parse_grid_cards(text):
        href = card_fields(card)["href"]
        listing = by_path.get(href)
        if not listing:
            print(f"skip card with no registry match: {href}")
            continue
        pairs.append((listing, card))
    if not pairs:
        raise SystemExit("no listing cards found in proprietes.html")
    return pairs


def rebuild_proprietes(cards: str) -> None:
    path = ROOT / "proprietes.html"
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(
        r'(<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">)\s*.*?(</div>\s*</div>\s*</main>)',
        re.DOTALL,
    )
    if not pattern.search(text):
        raise SystemExit("Could not find proprietes.html card grid")
    replacement = r"\1\n" + cards + "\n    " + r"\2"
    text = pattern.sub(replacement, text, count=1)
    path.write_text(text, encoding="utf-8")
    print("updated proprietes.html")


def update_king304_price() -> None:
    path = ROOT / "ca/qc/sherbrooke/les-nations/31-rue-king-o-app-304/index.html"
    if not path.exists():
        return
    text = path.read_text(encoding="utf-8")
    text = text.replace("1 300 $", "1 200 $")
    text = text.replace('"price": "1300"', '"price": "1200"')
    text = text.replace("1 300$/mois", "1 200$/mois")
    path.write_text(text, encoding="utf-8")
    print("updated King O 304 price to 1 200$")


def grouped_amount(digits: str, sep: str = " ") -> str:
    rev = digits[::-1]
    chunks = [rev[i : i + 3][::-1] for i in range(0, len(rev), 3)]
    return sep.join(reversed(chunks))


def patch_published_price(path: Path, detail: dict) -> bool:
    """Update a stale fiche price in place.

    A full page rewrite would drop addenda and financial sections that are not
    part of the generated template. Only the JSON-LD amount and the same
    grouped number in the visible copy change.
    """
    if not path.exists():
        return False
    live = numeric_price(detail)
    if not live or live == "0":
        return False
    text = path.read_text(encoding="utf-8")
    match = re.search(r'"price"\s*:\s*"(\d+)"', text)
    if not match or match.group(1) == live:
        return False
    old = match.group(1)
    updated = text.replace(f'"price": "{old}"', f'"price": "{live}"')
    for sep in (" ", "\u00a0"):
        old_shown = grouped_amount(old, sep)
        new_shown = grouped_amount(live, sep)
        if old_shown != new_shown and old_shown in updated:
            updated = updated.replace(old_shown, new_shown)
    if updated == text:
        return False
    path.write_text(updated, encoding="utf-8")
    print(f"patched price {old} -> {live} in {path.relative_to(ROOT)}")
    return True


def ensure_legacy_redirect(listing: dict) -> None:
    legacy = listing.get("legacyFile")
    if not legacy:
        return
    dest = canonical_url(listing)
    path = ROOT / legacy
    path.write_text(LEGACY_REDIRECT.format(canonical=dest), encoding="utf-8")


def main() -> int:
    if "--rewrite-links" in sys.argv:
        changed = rewrite_existing_listing_links()
        for path in changed:
            print(f"rewrote links: {path.relative_to(ROOT)}")
        print(f"done: {len(changed)} listing pages")
        return 0

    if "--local-pages" in sys.argv:
        rebuild_listing_surfaces(load_rendered_cards_from_proprietes())
        return 0

    registry = json.loads((ROOT / "data" / "properties.json").read_text(encoding="utf-8"))
    session = requests.Session()
    session.headers.update(
        {
            "User-Agent": "Mozilla/5.0 (compatible; CDF-refresh/1.0)",
            "Accept": "application/json",
            "X-Header-Api": api_key(),
            "Origin": "https://www.remax-quebec.com",
            "Referer": "https://www.remax-quebec.com/fr/resultats?BrokerId=24115&Sold=0",
        }
    )

    added = sync_registry_to_live(session, registry)
    listings = registry["listings"]
    pinned_uls = {item["uls"] for item in load_pinned_records()}

    details: dict[str, dict] = {}
    for listing in listings:
        uls = listing["uls"]
        print(f"fetch {uls}…")
        details[uls] = fetch_detail(session, uls)

    # Generate missing SEO pages; always rewrite pages for newly added ULS.
    for listing in listings:
        dest = (
            ROOT
            / listing["country"]
            / listing["province"]
            / listing["city"]
            / listing["sector"]
            / listing["street"]
            / "index.html"
        )
        detail = details[listing["uls"]]
        if not dest.exists() or listing["uls"] in added or listing["uls"] in pinned_uls:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(render_detail_page(listing, detail), encoding="utf-8")
            print(f"wrote {dest.relative_to(ROOT)}")
        else:
            patch_published_price(dest, detail)
        ensure_legacy_redirect(listing)

    rendered = [(listing, card_html(listing, details[listing["uls"]])) for listing in listings]
    rebuild_proprietes("\n".join(html for _listing, html in rendered))
    rebuild_listing_surfaces(rendered)
    update_king304_price()

    sys.path.insert(0, str(ROOT / "scripts"))
    from apply_seo_geo import write_sitemap, write_vercel_redirects

    write_sitemap(listings)
    write_vercel_redirects(listings)

    vercel_path = ROOT / "vercel.json"
    if vercel_path.exists():
        data = json.loads(vercel_path.read_text(encoding="utf-8"))
        redirects = data.get("redirects") or []
        extras = [
            "/ca/qc/milan/centre/505-chemin-de-la-yard",
            "/ca/qc/milan/centre/505-chemin-de-la-yard/",
            "/prop-505-chemin-de-la-yard-milan-26831137.html",
        ]
        existing = {r.get("source") for r in redirects}
        for source in extras:
            if source not in existing:
                redirects.append(
                    {"source": source, "destination": "/proprietes.html", "permanent": True}
                )
        data["redirects"] = redirects
        vercel_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        print("extended vercel sold redirects")

    print(f"done: {len(listings)} listings ({len(added)} new)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
