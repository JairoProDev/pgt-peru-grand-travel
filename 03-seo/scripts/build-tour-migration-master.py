#!/usr/bin/env python3
"""
Build complete Drupal migration packs for Jairo's 18 tours.

Merges: WP live + CSV SEO + drupal-paste tabs + catalogo + paquetes-modelo Drive.
Outputs per tour:
  - drupal-pack.json (full field map)
  - MIGRATION-README.md (human checklist)
  - assets/*.webp (optional --download-images)

Master inventory:
  - wp-export-tours-jairo/MIGRATION-MASTER-INVENTORY.csv

Usage:
  python3 03-seo/scripts/build-tour-migration-master.py
  python3 03-seo/scripts/build-tour-migration-master.py --download-images
  python3 03-seo/scripts/build-tour-migration-master.py --slug humantay-lake-full-day
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import date
from html import unescape
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "03-seo/datos/wp-export-tours-jairo"
TOURS_CSV = ROOT / "03-seo/datos/tours-jairo-2026-08-25.csv"
TABS_MANIFEST = OUT / "html-tabs-manifest.json"
CATALOGO = ROOT / "04-producto/datos/catalogo-maestro-2026-08-31/catalogo-tours.csv"
MODELO_CANON = ROOT / "04-producto/datos/paquetes-modelo-2026/csvs/paquetes-canonicos.csv"
MODELO_PRECIOS = ROOT / "04-producto/datos/paquetes-modelo-2026/csvs/precios-por-categoria.csv"
MODELO_ITIN = ROOT / "04-producto/datos/paquetes-modelo-2026/csvs/itinerarios-dias.csv"
SPRINT_CSV = ROOT / "03-seo/datos/drupal-sprint-jairo-2026-09-01/jairo-migracion-maestro.csv"

BASE = "https://www.perugrandtravel.com"
UA = "PGT-Migration-Master/3.0"
MASTER_VERSION = "2026-09-02-v4"

# Sidebar / related-tour promos that appear on many WP pages (not tour gallery)
CROSS_TOUR_NOISE = re.compile(
    r"(Ausangate|Rainbow-Mountain|Plataformas-de-Moray|Inca-Bridge-of-Qeswachaka|"
    r"Andean-Wedding|Machu-Picchu-and-Peru|Inca-Trail-to-Machu|South-Valley|"
    r"Maras-Moray|Planetarium|Corpus-Christi|Choquequirao|Spectacular-Cusco|"
    r"Wonder-of-Peru|Grand-Deluxe|Ballestas|Paracas|Nazca|Rainbow|7-lakes)",
    re.I,
)

SLUG_STOPWORDS = frozenset(
    {"full", "day", "days", "tour", "the", "and", "from", "by", "of", "to", "in", "a", "an"}
)

# Noise URLs to strip from gallery
NOISE_PATTERNS = re.compile(
    r"(favicon|logo-colour|cropped-peru|/br\.webp|/es-1\.webp|/it\.webp|"
    r"Machu-Picchu-and-Peru-Packages|Inca-Trail-to-Machu-Picchu\.webp|"
    r"Machu-Picchu\.webp$|whatsapp|payment|icon)",
    re.I,
)

GEO_PRESETS = {
    "cusco": {
        "geo_region": "PE-CUS",
        "geo_placename": "Cusco, Peru",
        "geo_position": "-13.5319;-71.9675",
        "icbm": "-13.5319, -71.9675",
    },
    "lima": {
        "geo_region": "PE-LIM",
        "geo_placename": "Lima, Peru",
        "geo_position": "-12.0464;-77.0428",
        "icbm": "-12.0464, -77.0428",
    },
    "amazon": {
        "geo_region": "PE-MDD",
        "geo_placename": "Puerto Maldonado, Amazon, Peru",
        "geo_position": "-12.5933;-69.1891",
        "icbm": "-12.5933, -69.1891",
    },
    "peru": {
        "geo_region": "PE",
        "geo_placename": "Peru",
        "geo_position": "-9.1900;-75.0152",
        "icbm": "-9.1900, -75.0152",
    },
}

TAB_FILES_RAW = {
    "description": "00-description.html",
    "itinerary": "01-tab-itinerary.html",
    "includes": "02-tab-includes-all.html",
    "included_only": "02a-included-only.html",
    "not_included": "02b-not-included.html",
    "what_to_bring": "02c-what-to-bring.html",
    "pricing": "03-tab-pricing.html",
}

EMPTY_TAB_THRESHOLD = 50  # bytes


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", errors="replace")


def fetch_json(url: str):
    return json.loads(fetch(url))


def load_csv_dict(path: Path, key_col: str) -> dict[str, dict]:
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return {r[key_col]: r for r in rows if r.get(key_col)}


def load_csv_rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def strip_html(html: str) -> str:
    text = re.sub(r"<script[^>]*>.*?</script>", "", html, flags=re.S | re.I)
    text = re.sub(r"<style[^>]*>.*?</style>", "", text, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    return unescape(re.sub(r"\s+", " ", text)).strip()


def is_tour_image(url: str) -> bool:
    if not url or "wp-content/uploads" not in url:
        return False
    if NOISE_PATTERNS.search(url):
        return False
    ext = Path(urlparse(url).path).suffix.lower()
    return ext in {".webp", ".jpg", ".jpeg", ".png"}


def slug_tokens(slug: str) -> list[str]:
    parts = re.split(r"[-_]", slug.lower())
    return [p for p in parts if len(p) >= 3 and p not in SLUG_STOPWORDS]


def image_relevance(url: str, slug: str, featured_url: str = "") -> int:
    """Higher = more likely real tour gallery image."""
    if url == featured_url:
        return 1000
    fname = Path(unquote(urlparse(url).path)).stem.lower()
    score = 0
    for tok in slug_tokens(slug):
        if tok in fname:
            score += 50
    # Portuguese / alternate spellings
    aliases = {
        "humantay": ("humantay", "lagoa"),
        "qeswachaka": ("qeswachaka", "qeswachaka", "qeswa"),
        "maras": ("maras", "moray", "salineras"),
        "salkantay": ("salkantay",),
        "choquequirao": ("choquequirao",),
        "machu": ("machu", "picchu"),
    }
    for key, variants in aliases.items():
        if key in slug and any(v in fname for v in variants):
            score += 40
    if CROSS_TOUR_NOISE.search(fname):
        score -= 300 if score < 80 else 50
    if re.search(r"-\d{2,4}x\d{2,4}(?:\.|$)", fname):
        score -= 10
    return score


def filter_gallery_urls(urls: list[str], slug: str, featured_url: str = "", max_items: int = 10) -> list[str]:
    scored = []
    seen = set()
    for u in urls:
        if not u or not is_tour_image(u) or u in seen:
            continue
        seen.add(u)
        scored.append((image_relevance(u, slug, featured_url), u))
    scored.sort(key=lambda x: (-x[0], x[1]))
    # Keep featured + images with positive relevance; fallback to top scored if empty
    picked = [u for s, u in scored if s >= 30 or u == featured_url]
    if not picked and scored:
        picked = [u for _, u in scored[:max_items]]
    elif featured_url and featured_url not in picked:
        picked.insert(0, featured_url)
    out = []
    for u in picked:
        if u not in out:
            out.append(u)
        if len(out) >= max_items:
            break
    return out


def filename_from_url(url: str) -> str:
    name = Path(unquote(urlparse(url).path)).name
    return re.sub(r"[^\w.\-]", "_", name)


def alt_from_filename(filename: str, tour_title: str) -> str:
    base = Path(filename).stem.replace("-", " ").replace("_", " ")
    base = re.sub(r"\s+", " ", base).strip().title()
    if len(base) < 8:
        return f"{tour_title} — Peru Grand Travel"
    return f"{base} — {tour_title} | Peru Grand Travel"


def infer_geo(slug: str, title: str, categories: str) -> dict:
    blob = f"{slug} {title} {categories}".lower()
    if any(x in blob for x in ("amazon", "rainforest", "maldonado", "selva")):
        return GEO_PRESETS["amazon"]
    if any(x in blob for x in ("lima", "huacachina", "ballestas", "paracas", "ica")):
        return GEO_PRESETS["lima"]
    if any(x in blob for x in ("cusco", "machu picchu", "salkantay", "humantay", "choquequirao", "inca", "sacred", "maras", "moray", "qeswachaka", "south valley", "planetarium", "corpus")):
        return GEO_PRESETS["cusco"]
    if "peru" in blob or "coast" in blob or "andes" in blob:
        return GEO_PRESETS["peru"]
    return GEO_PRESETS["cusco"]


def parse_price_from_pricing_html(html: str) -> str | None:
    if not html:
        return None
    # Prefer GROUP / per person row
    group = re.search(r"GROUP[^$]{0,200}US\$\s*([\d,]+)", html, re.I | re.S)
    if group:
        return group.group(1).replace(",", "")
    # First price in table body (skip headers)
    prices = re.findall(r"US\$\s*([\d,]+)", html)
    if prices:
        # Filter obvious wrong tiny prices
        nums = [int(p.replace(",", "")) for p in prices if int(p.replace(",", "")) >= 30]
        if nums:
            return str(min(nums))
    return None


def parse_wp_html(html: str) -> dict:
    days = list(dict.fromkeys(re.findall(r"(Day \d+:[^<]{15,200})", html, re.I)))
    days = [d.strip() for d in days]
    images = list(
        dict.fromkeys(
            re.findall(
                r"https://www\.perugrandtravel\.com/wp-content/uploads/[^\"'\s>]+\.(?:webp|jpg|jpeg|png)",
                html,
                re.I,
            )
        )
    )
    h1_m = re.search(r"<h1[^>]*>([^<]+)</h1>", html, re.I)
    og_img = re.search(r'property="og:image"\s+content="([^"]+)"', html, re.I)
    og_desc = re.search(r'property="og:description"\s+content="([^"]+)"', html, re.I)
    return {
        "h1": h1_m.group(1).strip() if h1_m else "",
        "itinerary_days": days,
        "image_urls_raw": images,
        "og_image": og_img.group(1) if og_img else "",
        "og_description": unescape(og_desc.group(1)) if og_desc else "",
    }


def tab_status(slug_dir: Path, tabs_bytes: dict | None) -> dict:
    paste = slug_dir / "drupal-paste"
    status = {}
    for key, fname in TAB_FILES_RAW.items():
        if tabs_bytes and fname in tabs_bytes:
            size = tabs_bytes.get(fname, 0)
        else:
            p = paste / fname
            size = p.stat().st_size if p.exists() else 0
        status[key] = {
            "file": fname,
            "bytes": size,
            "ok": size >= EMPTY_TAB_THRESHOLD,
            "empty": size < EMPTY_TAB_THRESHOLD,
        }
    return status


def infer_taxonomies(slug: str, row: dict, catalogo: dict | None) -> list[str]:
    tags = ["Peru"]
    blob = f"{slug} {row.get('Título', '')} {row.get('Categoría de tour', '')} {row.get('Etiquetas', '')}".lower()
    if any(x in blob for x in ("cusco", "humantay", "salkantay", "choquequirao", "inca", "maras", "moray", "qeswachaka", "sacred", "south valley", "planetarium", "corpus", "spectacular")):
        tags.append("Cusco")
    if "machu picchu" in blob or "mp" in slug:
        tags.append("Machu Picchu")
    if any(x in blob for x in ("trek", "salkantay", "choquequirao", "inca trail")):
        tags.append("Trek")
    if "salkantay" in blob:
        tags.append("Salkantay")
    if "day tour" in blob or "full day" in blob or "full-day" in slug:
        tags.append("Day Tours")
    if "luxury" in blob or "deluxe" in blob or "inkaterra" in blob or "casa andina" in blob:
        tags.append("Luxury")
    if "adventure" in blob or "trekking" in row.get("Estilo de viaje", "").lower():
        tags.append("Adventure")
    if "amazon" in blob or "rainforest" in blob:
        tags.append("Amazon")
    if "lima" in blob or "coast" in blob:
        tags.append("Lima")
    # dedupe preserve order
    seen = set()
    out = []
    for t in tags:
        if t not in seen:
            seen.add(t)
            out.append(t)
    return out


def sanitize_detail_value(value: str) -> str:
    if not value:
        return ""
    from html import unescape
    v = unescape(str(value)).strip()
    # CSS/HTML leaks (e.g. italic icon normalize → `19px ;" >`)
    if any(x in v for x in ("{", "}", "animation", "@keyframes", "transform:", "px", ";", '"', "'", "<", ">")):
        return ""
    if len(v) > 80:
        return ""
    return v


def infer_trip_details(slug: str, title: str, catalogo: dict | None, wp_days: list) -> list[dict]:
    details = []
    # Prefer title/slug over catalogo (catalogo sometimes leaks CSS from icon HTML)
    dur = ""
    m = re.search(r"(\d+)\s*[dD](?:/|\s|$|\-|ays)", title + " " + slug)
    if m:
        d = int(m.group(1))
        if d == 1:
            dur = "Full Day"
        else:
            n = d - 1
            dur = f"{d} Days / {n} Night{'s' if n != 1 else ''}"
    elif "full day" in title.lower() or "full-day" in slug:
        dur = "Full Day (~13h)" if "humantay" in slug else "Full Day"
    if not dur and catalogo:
        dur = sanitize_detail_value(catalogo.get("duracion", "") or "")
    if dur:
        details.append({"detail": "Duration", "value": dur})

    blob = f"{slug} {title}".lower()
    if any(x in blob for x in ("trek", "hike", "trail", "choquequirao", "salkantay", "inca")):
        details.append({"detail": "Difficulty", "value": "Moderate"})
    elif "express" in blob:
        details.append({"detail": "Difficulty", "value": "Easy"})
    elif "challenge" in blob or "moderate" in blob:
        details.append({"detail": "Difficulty", "value": "Moderate"})

    if any(x in blob for x in ("humantay", "salkantay", "rainbow", "choquequirao")):
        details.append({"detail": "Max altitude", "value": "~4,200 m / 13,780 ft"})

    if "luxury" in blob or "deluxe" in blob:
        details.append({"detail": "Tour type", "value": "Private Luxury"})
    elif "trek" in blob:
        details.append({"detail": "Tour type", "value": "Shared Group Trek"})
    else:
        details.append({"detail": "Tour type", "value": "Shared Group"})

    details.append({"detail": "Best season", "value": "Apr – Oct (dry season best)"})
    details.append({"detail": "Language", "value": "English / Spanish"})
    return details


def modelo_for_slug(slug: str, canon_rows: list, precios_rows: list, itin_rows: list) -> dict:
    matches = [r for r in canon_rows if r.get("web_slug") == slug and r.get("in_en") == "yes"]
    if not matches:
        matches = [r for r in canon_rows if r.get("web_slug") == slug]
    if not matches:
        return {"has_modelo": False}

    canon = matches[0]
    key = canon.get("canonical_key", "")
    prices = [r for r in precios_rows if r.get("web_slug") == slug]
    if not prices and key:
        prices = [r for r in precios_rows if r.get("canonical_key") == key]
    prices_en = [r for r in prices if r.get("lang") == "en"] or prices
    # Prefer TURISTICO / ECONOMICO categories
    cat_order = ("TURISTICO", "TURÍSTICO", "ECONOMICO", "ECONÓMICO", "PRIMERA")
    price_table = []
    for cat in cat_order:
        for p in prices_en:
            if p.get("categoria", "").upper().startswith(cat[:4]):
                price_table.append(
                    {
                        "category": p.get("categoria"),
                        "single": p.get("precio_single_recalc") or p.get("precio_single_cached"),
                        "double": p.get("precio_double_recalc") or p.get("precio_double_cached"),
                        "triple": p.get("precio_triple_recalc") or p.get("precio_triple_cached"),
                    }
                )
                break
    if not price_table and prices_en:
        p = prices_en[0]
        price_table.append(
            {
                "category": p.get("categoria"),
                "single": p.get("precio_single_recalc"),
                "double": p.get("precio_double_recalc"),
                "triple": p.get("precio_triple_recalc"),
            }
        )

    days = sorted(
        {
            r.get("title", "")
            for r in itin_rows
            if (r.get("web_slug") == slug or r.get("canonical_key") == key) and r.get("title")
        },
        key=lambda x: x,
    )

    return {
        "has_modelo": True,
        "canonical_key": key,
        "folder_en": canon.get("folder_en", ""),
        "langs": canon.get("langs", ""),
        "web_price_from": canon.get("web_priceFrom", ""),
        "on_web": canon.get("on_web", ""),
        "price_categories": price_table[:6],
        "itinerary_titles": days[:20],
    }


def resolve_price(slug: str, catalogo: dict | None, modelo: dict, pricing_html: str, wp_prices: list) -> dict:
    sources = []
    price = ""

    if catalogo and catalogo.get("precio_usd_web"):
        p = str(catalogo["precio_usd_web"]).strip()
        if p and p != "0":
            price = p.split(".")[0]
            sources.append("catalogo")

    if not price and modelo.get("web_price_from"):
        p = str(modelo["web_price_from"]).strip()
        if p and p != "0":
            price = p
            sources.append("modelo_canon")

    if not price:
        from_tab = parse_price_from_pricing_html(pricing_html)
        if from_tab:
            price = from_tab
            sources.append("pricing_tab_html")

    if not price and wp_prices:
        nums = [int(x.replace(",", "")) for x in wp_prices if int(x.replace(",", "")) >= 30]
        if nums:
            price = str(min(nums))
            sources.append("wp_html_scrape")

    verified = (
        "catalogo" in sources
        or "modelo_canon" in sources
        or "pricing_tab_html" in sources
        or "wp_live_verified" in sources
    )
    return {
        "usd": price,
        "source": "+".join(sources) if sources else "missing",
        "verified": verified,
        "note": "" if verified else "VERIFY manually in WP admin before publish",
    }


def download_image(url: str, dest: Path) -> dict | None:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=90) as r:
            data = r.read()
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        return {"local": str(dest.relative_to(dest.parent.parent)), "bytes": len(data), "url": url}
    except (urllib.error.HTTPError, urllib.error.URLError, OSError) as e:
        return {"url": url, "error": str(e)}


def compute_readiness(pack: dict) -> dict:
    score = 100
    gaps = []
    tabs = pack.get("content", {}).get("tabs_raw_status", {})
    for name, st in tabs.items():
        if st.get("empty") and name in ("what_to_bring", "not_included", "pricing", "includes"):
            sup_path = OUT / pack["slug"] / "modelo-supplement.json"
            if sup_path.exists():
                sup = json.loads(sup_path.read_text(encoding="utf-8"))
                filled = {
                    "what_to_bring": sup.get("what_to_bring"),
                    "not_included": sup.get("not_included"),
                    "pricing": sup.get("price_usd"),
                    "includes": sup.get("included"),
                }
                if filled.get(name) or (name == "pricing" and filled.get("pricing")):
                    continue
            score -= 5
            gaps.append(f"tab_empty:{name}")

    media = pack.get("media", {})
    gallery = media.get("gallery", [])
    local_count = sum(1 for g in gallery if g.get("local_file"))
    if gallery and local_count < len(gallery):
        missing = len(gallery) - local_count
        score -= min(15, missing * 3)
        gaps.append(f"images_missing_local:{missing}")

    if not pack.get("commerce", {}).get("price_verified"):
        score -= 10
        gaps.append("price_unverified")

    if not pack.get("modelo", {}).get("has_modelo"):
        if pack.get("classification", {}).get("duration_days", 0) > 1:
            score -= 5
            gaps.append("no_modelo_drive")

    clean = (OUT / pack["slug"] / "drupal-paste" / "clean").exists()
    if not clean and pack["slug"] != "humantay-lake-full-day":
        score -= 5
        gaps.append("no_clean_html_v2")

    drupal = pack.get("drupal_status", "pendiente")
    if drupal == "seo_ok":
        score = min(100, score)

    return {"score": max(0, score), "gaps": gaps}


def build_pack(
    slug: str,
    row: dict,
    catalogo: dict | None,
    tabs_manifest: dict,
    canon_rows: list,
    precios_rows: list,
    itin_rows: list,
    sprint_row: dict | None,
    download_images: bool,
) -> dict:
    slug_dir = OUT / slug
    paste = slug_dir / "drupal-paste"

    # WP fetch
    api_url = f"{BASE}/wp-json/wp/v2/tour?slug={slug}"
    items = fetch_json(api_url)
    if not items:
        raise ValueError(f"Tour not found in WP REST: {slug}")
    api = items[0]
    page_url = api.get("link") or f"{BASE}/tour/{slug}/"
    html = fetch(page_url)
    parsed = parse_wp_html(html)
    yoast = api.get("yoast_head_json") or {}

    featured_url = ""
    fm = api.get("featured_media")
    if fm:
        try:
            media = fetch_json(f"{BASE}/wp-json/wp/v2/media/{fm}")
            featured_url = media.get("source_url", "")
        except (urllib.error.HTTPError, json.JSONDecodeError):
            pass

    # Clean gallery — relevance filter drops sidebar promos
    raw_urls = [featured_url, parsed.get("og_image", ""), *parsed.get("image_urls_raw", [])]
    urls = filter_gallery_urls(raw_urls, slug, featured_url, max_items=10)

    pricing_html = ""
    pricing_path = paste / "03-tab-pricing.html"
    if pricing_path.exists():
        pricing_html = pricing_path.read_text(encoding="utf-8", errors="replace")

    wp_prices = re.findall(r"US\$\s*([\d,]+)", html)
    modelo = modelo_for_slug(slug, canon_rows, precios_rows, itin_rows)
    price_info = resolve_price(slug, catalogo, modelo, pricing_html, wp_prices)

    tabs_bytes = tabs_manifest.get(slug)
    tabs_st = tab_status(slug_dir, tabs_bytes)

    title = parsed["h1"] or api.get("title", {}).get("rendered", "") or row.get("Título", "")
    seo_title = yoast.get("title") or row.get("Título SEO", "")
    meta_desc = yoast.get("description") or row.get("Meta description", "") or parsed.get("og_description", "")
    keyword = row.get("Keyword principal", "")
    abstract = meta_desc[:157] + "..." if len(meta_desc) > 160 else meta_desc

    geo = infer_geo(slug, title, row.get("Categoría de tour", ""))
    taxonomies = infer_taxonomies(slug, row, catalogo)
    trip_details = infer_trip_details(slug, title, catalogo, parsed["itinerary_days"])

    # Existing humantay overrides
    product_id = None
    existing_json = OUT / f"{slug}.json"
    if existing_json.exists():
        old = json.loads(existing_json.read_text(encoding="utf-8"))
        product_id = old.get("product_id")
        if slug == "humantay-lake-full-day" and old.get("price_from_usd") == "90":
            price_info = {"usd": "90", "source": "wp_live_verified", "verified": True, "note": ""}

    # Media with SEO metadata
    assets_dir = slug_dir / "assets"
    gallery = []
    for i, url in enumerate(urls):
        fname = filename_from_url(url)
        entry = {
            "url": url,
            "filename": fname,
            "local_file": None,
            "bytes": None,
            "alt": alt_from_filename(fname, title),
            "title": title if i == 0 else alt_from_filename(fname, title),
            "role": "featured" if i == 0 else "gallery",
            "relevance": image_relevance(url, slug, featured_url),
        }
        if download_images:
            dest = assets_dir / fname
            if dest.exists():
                entry["local_file"] = f"assets/{fname}"
                entry["bytes"] = dest.stat().st_size
            else:
                dl = download_image(url, dest)
                if dl and dl.get("local"):
                    entry["local_file"] = f"assets/{fname}"
                    entry["bytes"] = dl.get("bytes")
                elif dl and dl.get("error"):
                    entry["download_error"] = dl["error"]
        elif (assets_dir / fname).exists():
            entry["local_file"] = f"assets/{fname}"
            entry["bytes"] = (assets_dir / fname).stat().st_size
        gallery.append(entry)

    featured = gallery[0] if gallery else {}

    duration_days = 0
    m = re.search(r"(\d+)\s*[dD]", title + slug)
    if m:
        duration_days = int(m.group(1))
    elif "full-day" in slug or "full day" in title.lower():
        duration_days = 1

    drupal_status = sprint_row.get("estado_drupal", "pendiente") if sprint_row else "pendiente"

    pack = {
        "slug": slug,
        "master_version": MASTER_VERSION,
        "generated": date.today().isoformat(),
        "sources": {
            "wp_url": page_url,
            "wp_rest": api_url,
            "csv_jairo": str(TOURS_CSV.relative_to(ROOT)),
            "tabs_dir": str((paste).relative_to(ROOT)) if paste.exists() else None,
            "catalogo": catalogo is not None,
            "modelo_drive": modelo.get("has_modelo", False),
        },
        "drupal_status": drupal_status,
        "product_id": product_id,
        "content": {
            "product_title": title,
            "description_file": "drupal-paste/00-description.html",
            "tabs_raw_status": tabs_st,
            "tabs_master_order": [
                "Overview",
                "Itinerary",
                "Included",
                "Pricing",
                "What to Bring",
            ],
            "itinerary_days_wp": parsed["itinerary_days"],
        },
        "commerce": {
            "price_usd": price_info["usd"],
            "price_source": price_info["source"],
            "price_verified": price_info["verified"],
            "price_note": price_info.get("note", ""),
            "compare_at_usd": None,
            "currency": "USD",
            "sku": slug,
            "price_display_note": "per person (double)" if duration_days > 1 else "per person",
            "active": True,
        },
        "classification": {
            "taxonomies": taxonomies,
            "trip_details": trip_details,
            "duration_days": duration_days,
            "wp_category": row.get("Categoría de tour", ""),
            "wp_style": row.get("Estilo de viaje", ""),
            "wp_tags": row.get("Etiquetas", ""),
        },
        "media": {
            "featured": featured,
            "gallery": gallery,
            "gallery_count": len(gallery),
            "local_count": sum(1 for g in gallery if g.get("local_file")),
        },
        "meta": {
            "basic": {
                "title": seo_title,
                "description": meta_desc,
                "abstract": abstract,
                "keywords": keyword,
            },
            "advanced": {
                **geo,
                "canonical": "[anymerce_product:url]",
                "robots": {
                    "index": True,
                    "follow": True,
                    "noindex": False,
                    "nofollow": False,
                    "noarchive": False,
                    "nosnippet": False,
                    "noimageindex": False,
                    "notranslate": False,
                },
                "max_snippet": -1,
                "max_video_preview": -1,
                "max_image_preview": "large",
            },
        },
        "path": {
            "alias": f"/tour/{slug}",
            "pathauto": False,
        },
        "authoring": {
            "by": "Jairo Saul",
            "uid": 6,
            "on": date.today().isoformat(),
        },
        "modelo": modelo,
        "gsc": {
            "clics": row.get("Clics", sprint_row.get("clics", "") if sprint_row else ""),
            "impresiones": row.get("Impresiones", sprint_row.get("impresiones", "") if sprint_row else ""),
            "posicion": row.get("Posición", ""),
        },
    }

    readiness = compute_readiness(pack)
    pack["readiness"] = readiness
    return pack


def write_migration_readme(slug: str, pack: dict) -> None:
    p = OUT / slug / "MIGRATION-README.md"
    r = pack["readiness"]
    tabs = pack["content"]["tabs_raw_status"]
    empty_tabs = [k for k, v in tabs.items() if v.get("empty")]
    lines = [
        f"# Migration pack — {pack['content']['product_title']}",
        "",
        f"**Score:** {r['score']}/100 · **Drupal:** {pack['drupal_status']} · **Generated:** {pack['generated']}",
        "",
        "## Quick copy (Drupal sidebar)",
        "",
        f"| Page title | `{pack['meta']['basic']['title']}` |",
        f"| Description | `{pack['meta']['basic']['description'][:120]}…` |",
        f"| Keywords | `{pack['meta']['basic']['keywords']}` |",
        f"| Alias | `{pack['path']['alias']}` |",
        f"| Price | US$ {pack['commerce']['price_usd'] or 'VERIFY'} ({pack['commerce']['price_source']}) |",
        "",
        "## GEO",
        "",
        f"- Region: {pack['meta']['advanced']['geo_region']}",
        f"- Place: {pack['meta']['advanced']['geo_placename']}",
        f"- Position: {pack['meta']['advanced']['geo_position']}",
        f"- ICBM: {pack['meta']['advanced']['icbm']}",
        "",
        "## Media",
        "",
        f"- Gallery URLs: {pack['media']['gallery_count']}",
        f"- Local files: {pack['media']['local_count']}",
        "",
        "## Gaps",
        "",
    ]
    if r["gaps"]:
        lines.extend(f"- {g}" for g in r["gaps"])
    else:
        lines.append("- None critical")
    if empty_tabs:
        lines.extend(["", "## Empty WP tabs (fill manually)", ""])
        lines.extend(f"- {t}" for t in empty_tabs)
    if pack["modelo"].get("has_modelo"):
        lines.extend(
            [
                "",
                "## Modelo Drive",
                "",
                f"- Folder EN: {pack['modelo'].get('folder_en', '')}",
                f"- Canonical: {pack['modelo'].get('canonical_key', '')}",
                f"- Price categories: {len(pack['modelo'].get('price_categories', []))}",
            ]
        )
    p.write_text("\n".join(lines) + "\n", encoding="utf-8")


def inventory_row(pack: dict) -> dict:
    tabs = pack["content"]["tabs_raw_status"]
    return {
        "slug": pack["slug"],
        "title": pack["content"]["product_title"],
        "readiness_score": pack["readiness"]["score"],
        "drupal_status": pack["drupal_status"],
        "product_id": pack.get("product_id") or "",
        "price_usd": pack["commerce"]["price_usd"],
        "price_verified": pack["commerce"]["price_verified"],
        "gallery_urls": pack["media"]["gallery_count"],
        "gallery_local": pack["media"]["local_count"],
        "tabs_empty": ";".join(k for k, v in tabs.items() if v.get("empty")),
        "has_modelo": pack["modelo"].get("has_modelo", False),
        "modelo_folder": pack["modelo"].get("folder_en", ""),
        "geo_placename": pack["meta"]["advanced"]["geo_placename"],
        "gaps": ";".join(pack["readiness"]["gaps"]),
        "seo_title_ok": bool(pack["meta"]["basic"]["title"]),
        "meta_desc_ok": bool(pack["meta"]["basic"]["description"]),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", action="append", help="Process one or more slugs")
    ap.add_argument("--download-images", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    tours = load_csv_dict(TOURS_CSV, "Slug")
    catalogo_all = load_csv_dict(CATALOGO, "slug_web")
    sprint_all = load_csv_dict(SPRINT_CSV, "slug")
    canon_rows = load_csv_rows(MODELO_CANON)
    precios_rows = load_csv_rows(MODELO_PRECIOS)
    itin_rows = load_csv_rows(MODELO_ITIN)

    tabs_manifest = {}
    if TABS_MANIFEST.exists():
        for item in json.loads(TABS_MANIFEST.read_text(encoding="utf-8")).get("ok", []):
            tabs_manifest[item["slug"]] = item.get("bytes", {})

    slugs = args.slug or list(tours.keys())
    inventory = []
    errors = []

    for slug in slugs:
        row = tours.get(slug)
        if not row:
            errors.append({"slug": slug, "error": "not in tours CSV"})
            continue
        try:
            print(f"Building {slug}...", flush=True)
            pack = build_pack(
                slug,
                row,
                catalogo_all.get(slug),
                tabs_manifest,
                canon_rows,
                precios_rows,
                itin_rows,
                sprint_all.get(slug),
                args.download_images,
            )
            if not args.dry_run:
                out_json = OUT / slug / "drupal-pack.json"
                out_json.parent.mkdir(parents=True, exist_ok=True)
                out_json.write_text(json.dumps(pack, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
                # Keep root {slug}.json in sync for legacy scripts
                legacy = {k: pack.get(k) or pack["commerce"].get(k.replace("price_from_usd", "price_usd"))
                          for k in [
                              "slug", "product_id", "seo_title", "meta_description", "keyword",
                          ]}
                legacy.update({
                    "slug": slug,
                    "url_wp": pack["sources"]["wp_url"],
                    "drupal_alias": pack["path"]["alias"] + "/",
                    "title": pack["content"]["product_title"],
                    "h1": pack["content"]["product_title"],
                    "seo_title": pack["meta"]["basic"]["title"],
                    "meta_description": pack["meta"]["basic"]["description"],
                    "keyword": pack["meta"]["basic"]["keywords"],
                    "price_from_usd": pack["commerce"]["price_usd"],
                    "featured_image": pack["media"]["featured"].get("url", ""),
                    "gallery_images": [g["url"] for g in pack["media"]["gallery"]],
                    "itinerary_days": pack["content"]["itinerary_days_wp"],
                    "note": f"Full pack: {slug}/drupal-pack.json",
                })
                (OUT / f"{slug}.json").write_text(
                    json.dumps(legacy, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
                )
                write_migration_readme(slug, pack)
            inventory.append(inventory_row(pack))
            print(f"  score={pack['readiness']['score']} price=${pack['commerce']['price_usd']} imgs={pack['media']['local_count']}/{pack['media']['gallery_count']}")
        except Exception as e:
            errors.append({"slug": slug, "error": str(e)})
            print(f"  ERROR: {e}", file=sys.stderr)

    if not args.dry_run and inventory:
        inv_path = OUT / "MIGRATION-MASTER-INVENTORY.csv"
        fields = list(inventory[0].keys())
        with inv_path.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(sorted(inventory, key=lambda r: -int(r["readiness_score"])))
        summary = {
            "date": date.today().isoformat(),
            "master_version": MASTER_VERSION,
            "tours": len(inventory),
            "errors": errors,
            "avg_score": round(sum(int(r["readiness_score"]) for r in inventory) / len(inventory), 1),
            "with_modelo": sum(1 for r in inventory if r["has_modelo"] == "True" or r["has_modelo"] is True),
        }
        (OUT / "MIGRATION-MASTER-SUMMARY.json").write_text(
            json.dumps(summary, indent=2) + "\n", encoding="utf-8"
        )
        print(f"\nInventory: {inv_path}")
        print(f"Summary: avg score {summary['avg_score']}, modelo {summary['with_modelo']}/{summary['tours']}")

    if errors:
        print(f"\n{len(errors)} errors", file=sys.stderr)
        for e in errors:
            print(f"  {e['slug']}: {e['error']}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
