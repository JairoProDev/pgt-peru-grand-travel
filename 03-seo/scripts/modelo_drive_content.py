#!/usr/bin/env python3
"""
Official supplement content from atendimento@ Drive (paquetes-modelo-2026).

When WP tabs are empty, pull includes / not-included / what-to-bring / pricing
from extracted PPTX decks — NOT from Ricardo/OTAS.

Usage (library):
  from modelo_drive_content import get_supplement
  get_supplement("qeswachaka-bridge-full-day")
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODELO = ROOT / "04-producto/datos/paquetes-modelo-2026"
DAY_TOURS_JSON = MODELO / "extracted/pptx/34911a01-single-tours-cusco-2024-pptx.json"
WONDER_PPTX_JSON = MODELO / "extracted/pptx/5b42177b-13d-wonder-of-peru-coast-andes-and-rainforest-pptx.json"
FICHAS = MODELO / "fichas"

# Match slide title keywords → web slug (order matters: more specific first)
DAY_TOUR_SLIDE_MATCH: list[tuple[str, list[str]]] = [
    ("qeswachaka-bridge-full-day", ["Q'eswachaka", "Qeswachaka"]),
    ("cusco-planetarium", ["Planetarium"]),
    ("tour-south-valley-cusco", ["South Valley"]),
    ("humantay-lake-full-day", ["Humantay Lake (13h", "Humantay Lake (13H"]),
    ("maras-moray-and-the-salineras-full-day", ["Maras – Moray", "Maras - Moray", "Maras, Moray", "Salineras            (7 hrs"]),
]

# Generic packing list — Day tours deck slide "WHAT TO TAKE – RECOMMENDATIONS"
DAY_TOUR_PACKING = [
    "Passport with at least 6 months validity",
    "Light daypack",
    "Refillable water bottle",
    "Sunscreen and lip balm",
    "Insect repellent",
    "Sunglasses and sunhat",
    "Layers for hot and cold weather",
    "Rain gear or poncho",
    "Comfortable walking shoes or boots",
    "Camera with spare battery",
    "Personal medications",
    "Cash in soles (small bills)",
]

# Wonder 13D — from EN PPTX slides 10 + 16
WONDER_NOT_INCLUDED = [
    "Drinks except those mentioned in the itinerary",
    "Meals except those mentioned in the itinerary",
    "Snacks not listed in the itinerary",
    "Phone calls",
    "Extra spending money",
    "Tips / gratuities",
    "Travel insurance",
    "Optional Huayna Picchu or Machu Picchu Mountain entrance",
    "International flights",
]

WONDER_PACKING = [
    "Passport with at least 6 months validity",
    "Light daypack for daily excursions",
    "Refillable water bottle",
    "Sunscreen and insect repellent",
    "Sunglasses and sunhat",
    "Clothing for coast, high Andes, and Amazon humidity",
    "Rain gear or poncho",
    "Long-sleeved shirts (Amazon / Machu Picchu)",
    "Comfortable walking shoes",
    "Swimwear for lodge pool (Amazon segment)",
    "Camera with extra memory and batteries",
    "Personal medications",
    "Cash in soles and USD for extras",
]

# Corpus Christi — seasonal; no Drive deck; ops-standard lists
CORPUS_WHAT_TO_BRING = [
    "Comfortable walking shoes",
    "Light rain jacket or poncho (June showers)",
    "Sunhat and sunglasses",
    "Sunscreen",
    "Camera for processions and Plaza de Armas",
    "Modest clothing for church and religious events",
    "Light layers — Cusco evenings are cool",
    "Refillable water bottle",
    "Personal medications",
    "Cash in soles for snacks and souvenirs",
]

CORPUS_NOT_INCLUDED = [
    "International flights",
    "Travel insurance",
    "Meals not mentioned in the itinerary",
    "Drinks and personal expenses",
    "Tips / gratuities",
    "Entrance tickets not listed as included",
]

PLANETARIUM_NOT_INCLUDED = [
    "Hotel in Cusco",
    "Meals and drinks",
    "Transport outside Regocijo Square pick-up window",
    "Travel insurance",
    "Tips / gratuities",
]


def _load_json(path: Path) -> dict | None:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return None


def _split_bullet_block(text: str, start_pat: str, end_pats: list[str]) -> list[str]:
    m = re.search(start_pat, text, re.I | re.S)
    if not m:
        return []
    rest = text[m.end() :]
    end = len(rest)
    for ep in end_pats:
        em = re.search(ep, rest, re.I)
        if em:
            end = min(end, em.start())
    block = rest[:end]
    items = []
    for line in re.split(r"[\n;]", block):
        line = re.sub(r"^[-–•]\s*", "", line.strip())
        line = re.sub(r"\s+", " ", line)
        if len(line) > 3 and not re.match(r"^(Price|Overnight|Meals|Value|DAY)\b", line, re.I):
            items.append(line)
    return items


def parse_day_tour_slide(text: str) -> dict:
    includes = _split_bullet_block(
        text,
        r"Includes?:",
        [r"Does not include", r"Price per person", r"Value per person", r"Price per person:"],
    )
    not_inc = _split_bullet_block(
        text,
        r"Does not include:",
        [r"Price per person", r"Value per person", r"Departure:"],
    )
    price_m = re.search(
        r"(?:Price per person in USD|Price per person:|Value per person in USD)\s*([\d,.]+)",
        text,
        re.I,
    )
    price = price_m.group(1).replace(",", "") if price_m else ""
    return {"included": includes, "not_included": not_inc, "price_usd": price}


def find_day_tour_slide(slug: str, deck: dict) -> str | None:
    for target_slug, keywords in DAY_TOUR_SLIDE_MATCH:
        if target_slug != slug:
            continue
        for slide in deck.get("slides", []):
            text = slide.get("text", "")
            if any(kw in text for kw in keywords):
                return text
    return None


def get_wonder_supplement() -> dict:
    ficha = FICHAS / "wonder-of-peru-coast-andes-and-rainforest-13d.md"
    included = []
    if ficha.exists():
        body = ficha.read_text(encoding="utf-8")
        in_inc = False
        for line in body.splitlines():
            if line.startswith("## Includes web"):
                in_inc = True
                continue
            if in_inc and line.startswith("##"):
                break
            if in_inc and line.startswith("- Day"):
                # flatten day includes to bullet points
                part = line.split(":", 1)[-1].strip()
                for seg in re.split(r"[;]", part):
                    seg = seg.strip(" -")
                    if len(seg) > 5:
                        included.append(seg)
    return {
        "source": "atendimento@ Drive — 13D Wonder of Peru PPTX + ficha",
        "source_file": str(WONDER_PPTX_JSON.relative_to(ROOT)),
        "included": included[:25],
        "not_included": WONDER_NOT_INCLUDED,
        "what_to_bring": WONDER_PACKING,
        "price_usd": "2159",
    }


def get_corpus_supplement() -> dict:
    return {
        "source": "atendimento@ — no deck 2026; ops-standard + WP description",
        "source_file": None,
        "included": [
            "Corpus Christi procession viewing in Cusco Plaza de Armas",
            "Sacred Valley tour (Moray, Ollantaytambo)",
            "Machu Picchu guided visit",
            "Professional bilingual guide on scheduled days",
            "Transport per itinerary",
        ],
        "not_included": CORPUS_NOT_INCLUDED,
        "what_to_bring": CORPUS_WHAT_TO_BRING,
        "price_usd": "",
        "price_note": "Seasonal festival — confirm 2026 rate with atendimento@ cotizador",
    }


def get_supplement(slug: str) -> dict | None:
    """Return official Drive supplement for slug, or None."""
    if slug == "wonder-of-peru-coast-andes-and-rainforest-13d":
        return get_wonder_supplement()

    if slug == "cusco-corpus-christi":
        return get_corpus_supplement()

    deck = _load_json(DAY_TOURS_JSON)
    if not deck:
        return None

    slide_text = find_day_tour_slide(slug, deck)
    if not slide_text:
        return None

    parsed = parse_day_tour_slide(slide_text)
    out = {
        "source": "atendimento@ Drive — Single tours Cusco 2024 PPTX",
        "source_file": str(DAY_TOURS_JSON.relative_to(ROOT)),
        "included": parsed["included"],
        "not_included": parsed["not_included"],
        "what_to_bring": list(DAY_TOUR_PACKING),
        "price_usd": parsed["price_usd"],
    }

    if slug == "cusco-planetarium":
        out["not_included"] = PLANETARIUM_NOT_INCLUDED
        if not out["included"]:
            out["included"] = ["Transportation and professional guide", "Planetarium experience and interpretation"]

    if slug == "qeswachaka-bridge-full-day" and not out["not_included"]:
        out["not_included"] = [
            "International flights",
            "Travel insurance",
            "Tips / gratitudes",
            "Personal expenses",
        ]

    return out


def write_supplement_files(slugs: list[str], out_base: Path) -> int:
    n = 0
    for slug in slugs:
        sup = get_supplement(slug)
        if not sup:
            continue
        p = out_base / slug / "modelo-supplement.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({"slug": slug, **sup}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        n += 1
    return n


if __name__ == "__main__":
    import sys

    slugs = sys.argv[1:] or [
        "qeswachaka-bridge-full-day",
        "cusco-planetarium",
        "wonder-of-peru-coast-andes-and-rainforest-13d",
        "cusco-corpus-christi",
        "tour-south-valley-cusco",
        "humantay-lake-full-day",
        "maras-moray-and-the-salineras-full-day",
    ]
    out = ROOT / "03-seo/datos/wp-export-tours-jairo"
    count = write_supplement_files(slugs, out)
    print(f"Wrote {count} modelo-supplement.json files")
