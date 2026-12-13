#!/usr/bin/env python3
"""
Generate drupal-paste/clean/ HTML for all Jairo tours.

Reads drupal-pack.json + raw drupal-paste/ → styled tabs with badges + SEO/GEO.
Markers are CSS-only (• ✓ ✕) — no per-item decorative emojis (GEO/AI-trust).

Usage:
  python3 03-seo/scripts/build-tour-clean-html.py
  python3 03-seo/scripts/build-tour-clean-html.py --slug salkantay-trek-4-days
  python3 03-seo/scripts/build-tour-clean-html.py --force
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from modelo_drive_content import get_supplement  # noqa: E402

OUT = ROOT / "03-seo/datos/wp-export-tours-jairo"
CSS_FILE = OUT / "_shared/tour-maestro-styles.css"
MASTER_VERSION = "2026-09-03-v7-badges-ul"

# Hand-crafted overview intros (gold copy — do not auto-degrade)
HANDCRAFTED = {
    "humantay-lake-full-day": {
        "lead": (
            "Stand before the turquoise waters of <strong>Humantay Lake</strong>, framed by the "
            "glaciers of Salkantay and Humantay. This full-day hike from Cusco is one of the Andes' "
            "most rewarding day trips — pure air, dramatic peaks, and photos you will keep forever."
        ),
        "highlights": [
            ("Early pickup", "from your Cusco hotel (~4:30 am)"),
            ("Scenic drive", "via Limatambo &amp; Mollepata"),
            ("2-hour hike", "from Soraypampa to the lagoon"),
            ("Glacier views", "of Humantay &amp; Salkantay"),
            ("Gear included", "walking sticks + rain poncho"),
            ("Meals", "breakfast &amp; buffet lunch in Mollepata"),
            ("Expert guide", "mountain rescue trained"),
            ("Safety kit", "oxygen &amp; first-aid on every departure"),
        ],
    },
}


def load_css_min() -> str:
    raw = CSS_FILE.read_text(encoding="utf-8")
    raw = re.sub(r"/\*.*?\*/", "", raw, flags=re.S)
    raw = re.sub(r"\s+", " ", raw).strip()
    return raw


def read_file(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="replace") if p.exists() else ""


def strip_tags(text: str) -> str:
    text = re.sub(r"<script[^>]*>.*?</script>", "", text, flags=re.S | re.I)
    text = re.sub(r"<style[^>]*>.*?</style>", "", text, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    return unescape(re.sub(r"\s+", " ", text)).strip()


def clean_wp_links(fragment: str) -> str:
    fragment = re.sub(
        r'<a[^>]*href="[^"]*perugrandtravel[^"]*"[^>]*>(.*?)</a>',
        r"\1",
        fragment,
        flags=re.S | re.I,
    )
    return fragment


def remove_noise(fragment: str) -> str:
    fragment = re.sub(r"<script[^>]*>.*?</script>", "", fragment, flags=re.S | re.I)
    fragment = re.sub(r'(?s)<form[^>]*wpcf7.*?</form>', "", fragment, flags=re.I)
    fragment = re.sub(r'(?s)<div[^>]*wpcf7[^>]*>.*?</div>', "", fragment, flags=re.I)
    fragment = re.sub(r"<i[^>]*></i>", "", fragment, flags=re.I)
    return fragment


def extract_list_items(fragment: str) -> list[str]:
    if not fragment or len(fragment.strip()) < 20:
        return []
    fragment = remove_noise(fragment)
    items: list[str] = []
    seen: set[str] = set()

    for m in re.finditer(r"<li[^>]*>(.*?)</li>", fragment, re.S | re.I):
        block = m.group(1)
        spans = re.findall(r"<span[^>]*>(.*?)</span>", block, re.S | re.I)
        if len(spans) >= 2 and re.match(r"^(Day \d+|Hotels)$", strip_tags(spans[0]), re.I):
            # Day-grouped includes: split second span by <br>
            raw = spans[1]
            parts = re.split(r"<br\s*/?>", raw, flags=re.I)
            for part in parts:
                text = strip_tags(part).strip(" -—;")
                if len(text) < 4:
                    continue
                key = text.lower()
                if key not in seen:
                    seen.add(key)
                    items.append(text)
            continue
        text = strip_tags(block)
        text = re.sub(r"\s*-\s*", " — ", text)
        text = text.strip(" —;")
        if len(text) < 4 or text.lower() in seen:
            continue
        if re.match(r"^Day \d+$", text, re.I):
            continue
        seen.add(text.lower())
        items.append(text)

    if not items:
        for m in re.finditer(r"<p[^>]*>(.*?)</p>", fragment, re.S | re.I):
            t = strip_tags(m.group(1))
            if len(t) > 8:
                items.append(t)
    return items


def highlight_items_from_included(included: list[str], pack: dict) -> list[tuple[str, str]]:
    """Pick best 8 highlight bullets from parsed includes. (title, subtitle)."""
    slug = pack.get("slug", "")
    blob = f"{slug} {pack.get('content', {}).get('product_title', '')}".lower()
    curated: list[tuple[str, str]] = []

    if any(x in blob for x in ("trek", "trail", "salkantay", "choquequirao", "inca")):
        curated.append(("Machu Picchu visit", "unforgettable finale"))
        curated.append(("Sky Camp lodging", "unique mountain experience"))
    if "amazon" in blob or "rainforest" in blob:
        curated.append(("Amazon rainforest", "wildlife & river excursions"))
    if "luxury" in blob or "deluxe" in blob or "inkaterra" in blob:
        curated.append(("Premium hotels", "curated comfort throughout"))
    if "full-day" in slug or "full day" in blob:
        curated.append(("Full-day adventure", "from Cusco with expert guide"))

    priority = (
        "professional guide",
        "machu picchu",
        "entrance",
        "train",
        "breakfast",
        "lunch",
        "dinner",
        "sky camp",
        "hotel",
        "transport",
        "oxygen",
        "assistance",
    )
    scored = []
    for item in included:
        low = item.lower()
        score = next((10 - i for i, p in enumerate(priority) if p in low), 0)
        if score <= 0 and len(item) < 20:
            continue
        short = item.split("—")[0].split(";")[0].strip()
        if len(short) > 60:
            short = short[:57] + "…"
        scored.append((score, short, ""))
    scored.sort(key=lambda x: -x[0])

    for _, tit, sub in scored:
        if tit.lower() not in {c[0].lower() for c in curated}:
            curated.append((tit, sub))
        if len(curated) >= 8:
            break
    return curated[:8]


def parse_itinerary_days(fragment: str) -> list[dict]:
    fragment = remove_noise(fragment)
    days: list[dict] = []
    chunks = re.split(r"(<h4[^>]*>Day \d+:[^<]+</h4>)", fragment, flags=re.I)
    i = 1
    while i < len(chunks):
        title_html = chunks[i]
        body = chunks[i + 1] if i + 1 < len(chunks) else ""
        title = strip_tags(title_html)
        if not title.lower().startswith("day"):
            i += 2
            continue
        paragraphs = []
        for pm in re.finditer(r"<p[^>]*>(.*?)</p>", body, re.S | re.I):
            inner = clean_wp_links(pm.group(1))
            inner = re.sub(r"<span[^>]*>(.*?)</span>", r"\1", inner, flags=re.S | re.I)
            inner = re.sub(r"<b[^>]*>(.*?)</b>", r"<strong>\1</strong>", inner, flags=re.S | re.I)
            t = inner.strip()
            if strip_tags(t) and "overnight" not in strip_tags(t).lower()[:12]:
                paragraphs.append(t)
        meta: dict[str, str] = {}
        for lm in re.finditer(r"<li[^>]*>(.*?)</li>", body, re.S | re.I):
            line = strip_tags(lm.group(1))
            if ":" in line:
                k, _, v = line.partition(":")
                meta[k.strip()] = v.strip()
        days.append({"title": title, "paragraphs": paragraphs[:4], "meta": meta})
        i += 2
    if not days:
        for line in re.findall(r"(Day \d+:[^<\n]{10,200})", fragment, re.I):
            days.append({"title": line.strip(), "paragraphs": [], "meta": {}})
    return days


def parse_pricing_rows(fragment: str) -> list[tuple[str, str, str]]:
    fragment = remove_noise(fragment)
    rows: list[tuple[str, str, str]] = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", fragment, re.S | re.I):
        if "wpcf7" in tr.lower() or "<th" in tr.lower():
            continue
        cells = [strip_tags(c) for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S | re.I)]
        cells = [c for c in cells if c]
        if len(cells) >= 3 and "service" not in cells[0].lower():
            rows.append((cells[0], cells[1], cells[2]))
        elif len(cells) == 2:
            rows.append((cells[0], "Per person", cells[1]))
    return rows


def sanitize_detail_value(value: str) -> str:
    if not value:
        return ""
    v = unescape(str(value)).strip()
    # CSS/HTML leaks from italic icon "normalization" (e.g. `19px ;" >`)
    if any(x in v for x in ("{", "}", "animation", "@keyframes", "transform:", "px", ";", '"', "'", "<", ">")):
        return ""
    if len(v) > 80:
        return ""
    return v


def esc(s: str) -> str:
    # Unescape first so WP entities (&#8217;) don't become visible &amp;#8217;
    return html.escape(unescape(s or ""), quote=False)


def decode_html_fragment(fragment: str) -> str:
    """Normalize WP HTML: decode entities, keep safe tags."""
    fragment = unescape(fragment or "")
    fragment = fragment.replace("\xa0", " ")
    return fragment


# Compact CSS for CKEditor-safe paste (full file still for Einel theme load).
CRITICAL_CSS = """
.pgt-wrap{max-width:720px}.pgt-lead{margin:0 0 1.1rem;line-height:1.65;color:#2d3748}
.pgt-badges{display:flex;flex-wrap:wrap;gap:.45rem;margin:0 0 1rem;padding:0;list-style:none}
.pgt-badges .pgt-badge,.pgt-badge{display:inline-block;margin:0;padding:.3rem .7rem;border-radius:999px;background:#f1f5f9;border:1px solid #e2e8f0;font-size:.82rem;font-weight:600;color:#1e3a5f;list-style:none}
.pgt-callout{margin:0 0 1.1rem;padding:.8rem 1rem;border-radius:8px;background:#f8fafc;border-left:3px solid #2563eb;font-size:.92rem;line-height:1.5;color:#1e3a5f}
.pgt-callout p{margin:0}.pgt-h{margin:0 0 .8rem;font-size:1.1rem;color:#1e3a5f;font-weight:700}
.pgt-grid-2{display:grid;grid-template-columns:1fr 1fr;gap:1.1rem 1.75rem}
@media(max-width:700px){.pgt-grid-2{grid-template-columns:1fr}}
.pgt-list{list-style:none;margin:0;padding:0}
.pgt-list li{position:relative;padding:.35rem 0 .35rem 1.7rem;line-height:1.5;color:#374151}
.pgt-list--check li::before{content:"✓";position:absolute;left:0;top:.35rem;color:#1b7a3d;font-weight:700}
.pgt-list--cross li::before{content:"✕";position:absolute;left:0;top:.35rem;color:#c62828;font-weight:700}
.pgt-list--dots li::before{content:"•";position:absolute;left:.2rem;top:.3rem;color:#d97706;font-size:1.1rem;font-weight:700}
.pgt-highlights li strong{color:#1e3a5f}
.pgt-day{border:1px solid #e5e7eb;border-radius:8px;margin:0 0 .55rem;background:#fff}
.pgt-day>summary{cursor:pointer;padding:.8rem 1rem;font-weight:600;color:#1e3a5f;background:#f8fafc;list-style:none}
.pgt-day>summary::-webkit-details-marker{display:none}
.pgt-day>summary::before{content:"+";display:inline-block;width:1rem;margin-right:.35rem;color:#64748b;font-weight:700}
.pgt-day[open]>summary::before{content:"−"}
.pgt-day__body{padding:.8rem 1rem 1rem;border-top:1px solid #e5e7eb;line-height:1.6;color:#444}
.pgt-day__meta{display:flex;flex-wrap:wrap;gap:.35rem .65rem;margin:.65rem 0 0;font-size:.88rem}
.pgt-day__chip{padding:.15rem .5rem;border:1px solid #e5e7eb;border-radius:6px;background:#fff;color:#475569}
.pgt-table{width:100%;border-collapse:collapse;margin:.65rem 0 0;font-size:.95rem}
.pgt-table th{background:#2563eb;color:#fff;font-size:.78rem;padding:.65rem;text-align:center}
.pgt-table td{padding:.65rem;text-align:center;background:#f8fafc;border-bottom:1px solid #e5e7eb;font-weight:600;color:#1e3a5f}
.pgt-price-hero{display:inline-flex;align-items:baseline;gap:.3rem;margin:.45rem 0 0;padding:.55rem .9rem;border-radius:8px;background:#eff6ff;border:1px solid #93c5fd}
.pgt-price-hero__from{font-size:.85rem;color:#64748b}.pgt-price-hero__amt{font-size:1.4rem;font-weight:800;color:#1d4ed8}
.pgt-price-hero__note{font-size:.82rem;color:#64748b}
.pgt-note{margin:.65rem 0 0;font-size:.9rem;color:#64748b;line-height:1.5}
.pgt-seo-foot{margin-top:1.1rem;padding-top:.75rem;border-top:1px dashed #e5e7eb;font-size:.82rem;color:#94a3b8}
""".replace("\n", "")


def style_block(extra: str = "") -> str:
    # Compact CSS only — full tour-maestro-styles.css goes in the theme (Einel).
    # Prefer .ck.html / .nostyle.html for paste when theme CSS is not loaded.
    return f"<style data-pgt=\"{MASTER_VERSION}\">{CRITICAL_CSS}{extra}</style>"


def strip_style(html_frag: str) -> str:
    """HTML with pgt-* classes but no <style> — needs theme CSS once."""
    return re.sub(r"<style\b[^>]*>.*?</style>\s*", "", html_frag, flags=re.I | re.S).strip()


def to_ckeditor_html(html_frag: str) -> str:
    """
    CKEditor 5–friendly markup: only tags editors create with toolbar buttons
    (p, h3, h4, ul, ol, li, strong, em, table, a). No <style>, no custom classes,
    no <details>. Markers ✓ ✕ • are plain text so non-devs can edit visually.
    """
    s = strip_style(html_frag)
    # details → heading + paragraphs (before stripping classes)
    s = re.sub(
        r"<details[^>]*>\s*<summary>(.*?)</summary>\s*<div[^>]*>(.*?)</div>\s*</details>",
        lambda m: f"<h4>{m.group(1)}</h4>\n{m.group(2)}",
        s,
        flags=re.I | re.S,
    )

    def list_mark(ul_open: str, before: str) -> str:
        low = f"{ul_open} {before}".lower()
        if "pgt-list--cross" in low or "not included" in before.lower():
            return "✕"
        if "pgt-list--check" in low or "what to bring" in before.lower() or "what's included" in before.lower() or "whats included" in before.lower():
            return "✓"
        if "pgt-badge" in low or "pgt-badges" in low:
            return ""
        if "pgt-list--dots" in low or "highlight" in before.lower():
            return "•"
        if "included" in before.lower() and "not included" not in before.lower():
            return "✓"
        return "•"

    parts = []
    last = 0
    for m in re.finditer(r"(<ul\b[^>]*>)(.*?)(</ul>)", s, flags=re.I | re.S):
        parts.append(s[last : m.start()])
        before = s[max(0, m.start() - 160) : m.start()]
        mark = list_mark(m.group(1), before)
        inner = m.group(2)
        if mark:
            inner = re.sub(r"<li\b[^>]*>", f"<li>{mark} ", inner, flags=re.I)
        else:
            inner = re.sub(r"<li\b[^>]*>", "<li>", inner, flags=re.I)
        parts.append(f"<ul>{inner}</ul>")
        last = m.end()
    parts.append(s[last:])
    s = "".join(parts)

    s = re.sub(r"</?div\b[^>]*>", "", s, flags=re.I)
    s = re.sub(r'\sclass="[^"]*"', "", s, flags=re.I)
    s = re.sub(r"<span\b[^>]*>", "", s, flags=re.I)
    s = re.sub(r"</span>", "", s, flags=re.I)
    s = re.sub(r"<h3\b[^>]*>", "<h3>", s, flags=re.I)
    s = re.sub(r"<h4\b[^>]*>", "<h4>", s, flags=re.I)
    s = re.sub(r"<p\b[^>]*>", "<p>", s, flags=re.I)
    s = re.sub(r"<table\b[^>]*>", "<table>", s, flags=re.I)
    s = re.sub(r"<thead\b[^>]*>", "<thead>", s, flags=re.I)
    s = re.sub(r"<tbody\b[^>]*>", "<tbody>", s, flags=re.I)
    s = re.sub(r"<tr\b[^>]*>", "<tr>", s, flags=re.I)
    s = re.sub(r"<th\b[^>]*>", "<th>", s, flags=re.I)
    s = re.sub(r"<td\b[^>]*>", "<td>", s, flags=re.I)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


def badges_html(trip_details: list[dict]) -> str:
    # Use <ul>/<li> — CKEditor 5 merges adjacent <span class="pgt-badge"> into one pill.
    parts = []
    for d in trip_details:
        val = sanitize_detail_value(d.get("value", ""))
        if not val:
            continue
        parts.append(
            f'<li class="pgt-badge"><strong>{esc(d["detail"])}:</strong> {esc(val)}</li>'
        )
    if not parts:
        return ""
    return f'<ul class="pgt-badges">{"".join(parts)}</ul>'


def geo_callout(pack: dict) -> str:
    adv = pack.get("meta", {}).get("advanced", {})
    place = adv.get("geo_placename", "Peru")
    kw = pack.get("meta", {}).get("basic", {}).get("keywords", "")
    title = pack.get("content", {}).get("product_title", "")
    return (
        f'<div class="pgt-callout pgt-callout--geo">'
        f"<p><strong>{esc(place)}</strong> — {esc(title)}. "
        f"For travelers searching <strong>{esc(kw or title)}</strong> "
        f"from Cusco, Peru.</p></div>"
    )


def seo_foot(pack: dict) -> str:
    adv = pack.get("meta", {}).get("advanced", {})
    return (
        f'<p class="pgt-seo-foot">'
        f"Peru Grand Travel · {esc(adv.get('geo_placename', 'Peru'))} · "
        f"Region {esc(adv.get('geo_region', 'PE'))}"
        f"</p>"
    )


def build_description(pack: dict, raw: str) -> str:
    hc = HANDCRAFTED.get(pack["slug"], {})
    if hc.get("lead"):
        return f"<p>{hc['lead']}</p>"
    raw = decode_html_fragment(clean_wp_links(remove_noise(raw)))
    ps = re.findall(r"<p[^>]*>(.*?)</p>", raw, re.S | re.I)
    cleaned = []
    for p in ps[:2]:
        p = re.sub(r"<span[^>]*>(.*?)</span>", r"\1", p, flags=re.S)
        p = re.sub(r"<b[^>]*>(.*?)</b>", r"<strong>\1</strong>", p, flags=re.S | re.I)
        p = decode_html_fragment(p)
        if strip_tags(p):
            cleaned.append(f"<p>{p.strip()}</p>")
    if cleaned:
        return "\n".join(cleaned)
    meta = pack.get("meta", {}).get("basic", {}).get("description", "")
    return f"<p>{esc(meta)}</p>" if meta else f"<p>{esc(pack['content']['product_title'])}</p>"


def build_overview(pack: dict, included: list[str]) -> str:
    slug = pack["slug"]
    trip = pack.get("classification", {}).get("trip_details", [])
    hc = HANDCRAFTED.get(slug, {})

    if hc.get("highlights"):
        lis = "".join(
            f"<li><strong>{tit}</strong> — {sub}</li>" for tit, sub in hc["highlights"]
        )
        lead = hc.get("lead", "")
        intro = f'<p class="pgt-lead">{lead}</p>' if lead else ""
    else:
        desc_path = OUT / slug / "drupal-paste" / "00-description.html"
        raw_desc = read_file(desc_path)
        intro_p = build_description(pack, raw_desc)
        intro = intro_p.replace("<p>", '<p class="pgt-lead">', 1)
        highlights = highlight_items_from_included(included, pack)
        lis = "".join(
            f"<li><strong>{esc(tit)}</strong>{(' — ' + esc(sub)) if sub else ''}</li>"
            for tit, sub in highlights
        )

    return (
        f"{style_block()}"
        f'<div class="pgt-wrap">'
        f"{intro}"
        f"{badges_html(trip)}"
        f"{geo_callout(pack)}"
        f'<h3 class="pgt-h">Tour Highlights</h3>'
        f'<ul class="pgt-list pgt-list--dots pgt-grid-2 pgt-highlights">{lis}</ul>'
        f"{seo_foot(pack)}"
        f"</div>"
    )


def build_itinerary(pack: dict, raw: str) -> str:
    days = parse_itinerary_days(raw)
    if not days:
        wp_days = pack.get("content", {}).get("itinerary_days_wp", [])
        days = [{"title": d, "paragraphs": [], "meta": {}} for d in wp_days]

    parts = []
    for i, day in enumerate(days):
        open_attr = ' open' if i == 0 else ""
        body_ps = "".join(f"<p>{p}</p>" for p in day.get("paragraphs", []))
        if not body_ps and day.get("title"):
            body_ps = f"<p>Detailed schedule for {esc(day['title'])} — see inclusions for meals and transfers.</p>"
        chips = []
        for k, v in day.get("meta", {}).items():
            chips.append(f'<span class="pgt-day__chip"><strong>{esc(k)}:</strong> {esc(v)}</span>')
        meta_html = f'<div class="pgt-day__meta">{"".join(chips)}</div>' if chips else ""
        parts.append(
            f'<details class="pgt-day"{open_attr}>'
            f"<summary>{esc(day['title'])}</summary>"
            f'<div class="pgt-day__body">{body_ps}{meta_html}</div>'
            f"</details>"
        )

    return (
        f"{style_block()}"
        f'<div class="pgt-wrap">'
        f'<h3 class="pgt-h">Day-by-Day Itinerary</h3>'
        f"{''.join(parts) if parts else '<p>Itinerary details coming soon.</p>'}"
        f"{seo_foot(pack)}"
        f"</div>"
    )


def build_included(pack: dict, inc: list[str], not_inc: list[str]) -> str:
    # Match colleagues' pattern: green checks / red crosses — no emoji clutter.
    inc_lis = "".join(f"<li>{esc(x)}</li>" for x in inc[:20])
    not_lis = "".join(f"<li>{esc(x)}</li>" for x in not_inc[:20])
    if not inc_lis:
        inc_lis = "<li>See tour description for included services.</li>"
    if not not_lis:
        not_lis = (
            "<li>International flights</li>"
            "<li>Travel insurance</li>"
            "<li>Personal expenses &amp; tips</li>"
        )

    return (
        f"{style_block()}"
        f'<div class="pgt-wrap pgt-grid-2">'
        f"<div>"
        f'<h3 class="pgt-h">What&apos;s Included</h3>'
        f'<ul class="pgt-list pgt-list--check">{inc_lis}</ul>'
        f"</div>"
        f"<div>"
        f'<h3 class="pgt-h">Not Included</h3>'
        f'<ul class="pgt-list pgt-list--cross">{not_lis}</ul>'
        f"</div>"
        f"</div>"
    )


def build_pricing(pack: dict, raw: str) -> str:
    rows = parse_pricing_rows(raw)
    price = pack.get("commerce", {}).get("price_usd", "")
    modelo_cats = pack.get("modelo", {}).get("price_categories", [])

    tbody = ""
    if modelo_cats:
        for cat in modelo_cats[:5]:
            cname = cat.get("category", "Category")
            dbl = cat.get("double") or cat.get("single") or "—"
            tbody += (
                f"<tr><td>{esc(cname)}</td><td>Double</td><td>US$ {esc(str(dbl))}</td></tr>"
            )
    elif rows:
        for svc, trav, pr in rows:
            pr = re.sub(r"\s+", " ", pr)
            if not pr.upper().startswith("US"):
                pr = f"US$ {pr}"
            tbody += f"<tr><td>{esc(svc)}</td><td>{esc(trav)}</td><td>{esc(pr)}</td></tr>"
    elif price:
        tbody = f"<tr><td>Group</td><td>Per person</td><td>US$ {esc(price)}.00</td></tr>"

    note = pack.get("commerce", {}).get("price_display_note", "per person")
    duration = pack.get("classification", {}).get("duration_days", 0)
    svc_type = "shared group departure" if duration <= 1 else "land package (hotels per category)"

    price_hero = ""
    if price:
        price_hero = (
            f'<div class="pgt-price-hero">'
            f'<span class="pgt-price-hero__from">From</span>'
            f'<span class="pgt-price-hero__amt">US$ {esc(price)}</span>'
            f'<span class="pgt-price-hero__note">{esc(note)}</span>'
            f"</div>"
        )

    empty_row = "<tr><td colspan=\"3\">Contact us for a quote</td></tr>"
    table_body = tbody if tbody else empty_row
    return (
        f"{style_block()}"
        f'<div class="pgt-wrap">'
        f'<h3 class="pgt-h">Pricing</h3>'
        f'<p class="pgt-note">All prices in <strong>USD</strong>. {esc(svc_type.capitalize())}. '
        f"Rates confirmed at booking — no hidden fees from Peru Grand Travel.</p>"
        f"{price_hero}"
        f'<table class="pgt-table"><thead><tr>'
        f"<th>Service</th><th>Travelers</th><th>Price</th>"
        f"</tr></thead><tbody>{table_body}</tbody></table>"
        f'<p class="pgt-note"><strong>Tip:</strong> Book early in dry season (Apr–Oct) for best availability.</p>'
        f"{seo_foot(pack)}"
        f"</div>"
    )


def build_what_to_bring(pack: dict, items: list[str]) -> str:
    if not items:
        return (
            f"{style_block()}"
            f'<div class="pgt-wrap"><p class="pgt-note">Packing list will be confirmed with your travel advisor.</p></div>'
        )
    blob = pack.get("slug", "")
    alt_note = (
        "Pack for high altitude (~4,200 m) and changing mountain weather."
        if any(x in blob for x in ("humantay", "salkantay", "choquequirao", "trek"))
        else "Pack layers — Andean days can be warm and nights cool."
    )
    lis = "".join(f"<li>{esc(x)}</li>" for x in items[:16])
    return (
        f"{style_block()}"
        f'<div class="pgt-wrap">'
        f'<h3 class="pgt-h">What to Bring</h3>'
        f'<p class="pgt-note">{esc(alt_note)}</p>'
        f'<ul class="pgt-list pgt-list--check pgt-grid-2">{lis}</ul>'
        f"{seo_foot(pack)}"
        f"</div>"
    )


def write_clean(slug: str, pack: dict, paste: Path, clean: Path) -> dict:
    clean.mkdir(parents=True, exist_ok=True)

    raw_desc = read_file(paste / "00-description.html")
    raw_itin = read_file(paste / "01-tab-itinerary.html")
    raw_inc = read_file(paste / "02a-included-only.html") or read_file(paste / "02-tab-includes-all.html")
    raw_not = read_file(paste / "02b-not-included.html")
    raw_bring = read_file(paste / "02c-what-to-bring.html")
    raw_price = read_file(paste / "03-tab-pricing.html")

    included = extract_list_items(raw_inc)
    not_included = extract_list_items(raw_not)
    bring = extract_list_items(raw_bring)

    supplement = get_supplement(slug)
    if supplement:
        sup_path = OUT / slug / "modelo-supplement.json"
        sup_path.write_text(
            json.dumps({"slug": slug, **supplement}, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        if len(included) < 3 and supplement.get("included"):
            included = supplement["included"]
        if len(not_included) < 2 and supplement.get("not_included"):
            not_included = supplement["not_included"]
        if len(bring) < 3 and supplement.get("what_to_bring"):
            bring = supplement["what_to_bring"]
        if supplement.get("price_usd") and not pack.get("commerce", {}).get("price_verified"):
            pack.setdefault("commerce", {})["price_usd"] = supplement["price_usd"]
            pack["commerce"]["price_source"] = "modelo_drive_pptx"

    files = {
        "00-description.html": build_description(pack, raw_desc),
        "01-tab-overview.html": build_overview(pack, included),
        "02-tab-itinerary.html": build_itinerary(pack, raw_itin),
        "03-tab-included.html": build_included(pack, included, not_included),
        "04-tab-pricing.html": build_pricing(pack, raw_price),
        "05-tab-what-to-bring.html": build_what_to_bring(pack, bring),
    }

    written = {}
    for name, content in files.items():
        path = clean / name
        path.write_text(content + "\n", encoding="utf-8")
        written[name] = path.stat().st_size
        # nostyle: same markup/classes, no <style> (theme CSS once — Einel)
        if name.startswith(("01-", "02-", "03-", "04-", "05-")):
            base = name.replace(".html", "")
            ns = strip_style(content) + "\n"
            (clean / f"{base}.nostyle.html").write_text(ns, encoding="utf-8")
            # ck: toolbar-native tags only — paste in Source; editable in visual mode
            ck = to_ckeditor_html(content) + "\n"
            (clean / f"{base}.ck.html").write_text(ck, encoding="utf-8")
            written[f"{base}.ck.html"] = len(ck.encode("utf-8"))

    # pack.json for importer (legacy + clean)
    # Prefer .ck.html when theme CSS is not loaded (Einel policy).
    clean_pack = {
        "slug": slug,
        "product_id": pack.get("product_id"),
        "title": pack["content"]["product_title"],
        "seo_title": pack["meta"]["basic"]["title"],
        "meta_description": pack["meta"]["basic"]["description"],
        "keyword": pack["meta"]["basic"]["keywords"],
        "alias": pack["path"]["alias"],
        "price_usd": pack["commerce"]["price_usd"],
        "sku": pack["commerce"]["sku"],
        "description_file": "00-description.html",
        "tabs": [
            {"label": "Overview", "file": "01-tab-overview.ck.html"},
            {"label": "Itinerary", "file": "02-tab-itinerary.ck.html"},
            {"label": "Included", "file": "03-tab-included.ck.html"},
            {"label": "Pricing", "file": "04-tab-pricing.ck.html"},
            {"label": "What to Bring", "file": "05-tab-what-to-bring.ck.html"},
        ],
        "tabs_styled": [
            {"label": "Overview", "file": "01-tab-overview.html"},
            {"label": "Itinerary", "file": "02-tab-itinerary.html"},
            {"label": "Included", "file": "03-tab-included.html"},
            {"label": "Pricing", "file": "04-tab-pricing.html"},
            {"label": "What to Bring", "file": "05-tab-what-to-bring.html"},
        ],
        "taxonomies": pack["classification"]["taxonomies"],
        "trip_details": pack["classification"]["trip_details"],
        "meta_advanced": pack["meta"]["advanced"],
        "gallery": [g.get("local_file") or g.get("url") for g in pack.get("media", {}).get("gallery", [])],
        "master_version": MASTER_VERSION,
        "modelo_supplement": supplement.get("source") if supplement else None,
        "paste_mode": "ckeditor_native",
    }
    (clean / "pack.json").write_text(
        json.dumps(clean_pack, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return written


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", action="append")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    slugs = args.slug or [
        p.parent.name
        for p in OUT.glob("*/drupal-pack.json")
    ]
    slugs = sorted(set(slugs))
    ok, err = 0, 0

    for slug in slugs:
        pack_path = OUT / slug / "drupal-pack.json"
        if not pack_path.exists():
            print(f"SKIP {slug}: no drupal-pack.json", file=sys.stderr)
            err += 1
            continue
        pack = json.loads(pack_path.read_text(encoding="utf-8"))
        paste = OUT / slug / "drupal-paste"
        clean = paste / "clean"
        if clean.exists() and not args.force and slug == "humantay-lake-full-day":
            # Regenerate humantay anyway for v4 design
            pass
        try:
            sizes = write_clean(slug, pack, paste, clean)
            ok += 1
            print(f"OK {slug}: " + ", ".join(f"{k}={v}b" for k, v in sizes.items()))
        except Exception as e:
            err += 1
            print(f"ERR {slug}: {e}", file=sys.stderr)

    print(f"\nDone: {ok} ok, {err} errors")
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main())
