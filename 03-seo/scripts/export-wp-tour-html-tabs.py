#!/usr/bin/env python3
"""
Extrae HTML de tabs desde la página WP en vivo → archivos listos para pegar en Drupal.

Uso:
  python3 03-seo/scripts/export-wp-tour-html-tabs.py
  python3 03-seo/scripts/export-wp-tour-html-tabs.py --slug humantay-lake-full-day

Salida: 03-seo/datos/wp-export-tours-jairo/{slug}/drupal-paste/
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import urllib.request
from datetime import date
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOURS_CSV = ROOT / "03-seo/datos/tours-jairo-2026-08-25.csv"
OUT_BASE = ROOT / "03-seo/datos/wp-export-tours-jairo"
BASE = "https://www.perugrandtravel.com"
UA = "PGT-HTML-Export/1.0"

# Orden de secciones en Tourmaster (anchor ids en la página live)
SECTIONS = [
    ("description", "detail", "itinerary"),  # solo párrafo intro → campo Description
    ("tab-itinerary", "itinerary", "includes"),
    ("tab-includes", "includes", "prices"),  # incluye Not included + Optional + What to take
    ("tab-pricing", "prices", "reviews"),
]


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.read().decode("utf-8", errors="replace")


def find_anchor(html: str, anchor: str) -> int:
    """Posición del id="anchor" en el HTML."""
    for pat in (
        rf'\bid="{re.escape(anchor)}"',
        rf"\bid='{re.escape(anchor)}'",
    ):
        m = re.search(pat, html, re.I)
        if m:
            return m.start()
    return -1


def slice_between(html: str, start_id: str, end_id: str) -> str:
    s = find_anchor(html, start_id)
    if s < 0:
        return ""
    e = find_anchor(html, end_id)
    if e < 0 or e <= s:
        chunk = html[s:]
    else:
        chunk = html[s:e]
    return chunk


def clean_for_ckeditor(fragment: str) -> str:
    """Quita scripts, estilos inline pesados y clases WP; conserva estructura."""
    fragment = re.sub(r"<script[^>]*>.*?</script>", "", fragment, flags=re.S | re.I)
    fragment = re.sub(r"<style[^>]*>.*?</style>", "", fragment, flags=re.S | re.I)
    fragment = re.sub(r'\s(class|style|data-[a-z-]+)="[^"]*"', "", fragment, flags=re.I)
    fragment = re.sub(r"\s(class|style)='[^']*'", "", fragment, flags=re.I)
    # Iconos font-awesome → bullet simple en listas (CKEditor no tiene FA)
    fragment = re.sub(r"<i[^>]*></i>", "", fragment, flags=re.I)
    fragment = re.sub(r"<span[^>]*>\s*</span>", "", fragment, flags=re.I)
    fragment = re.sub(r"\n{3,}", "\n\n", fragment)
    return fragment.strip()


def extract_description_only(fragment: str) -> str:
    """Primer bloque de texto bajo #detail (Overview)."""
    m = re.search(
        r'gdlr-core-text-box-item-content[^>]*>(.*?)</div>\s*</div>\s*</div>',
        fragment,
        re.S | re.I,
    )
    if m:
        return clean_for_ckeditor(m.group(1))
    ps = re.findall(r"<p[^>]*>.*?</p>", fragment, re.S | re.I)
    if ps:
        return clean_for_ckeditor("\n".join(ps[:3]))
    return clean_for_ckeditor(fragment)


def extract_includes_sub(fragment: str, title: str) -> str:
    """Sub-sección por título h3 (What's Not Included, etc.)."""
    pat = rf"<h3[^>]*>.*?{re.escape(title)}.*?</h3>(.*?)(?=<h3|$)"
    m = re.search(pat, fragment, re.S | re.I)
    return clean_for_ckeditor(m.group(1)) if m else ""


def export_slug(slug: str, url: str) -> dict:
    html = fetch(url)
    out_dir = OUT_BASE / slug / "drupal-paste"
    out_dir.mkdir(parents=True, exist_ok=True)

    files: dict[str, str] = {}

    # Description (campo principal, no tab)
    detail_chunk = slice_between(html, "detail", "itinerary")
    desc = extract_description_only(detail_chunk)
    files["00-description.html"] = desc

    # Tab Itinerary
    itin_chunk = slice_between(html, "itinerary", "includes")
    files["01-tab-itinerary.html"] = clean_for_ckeditor(itin_chunk)

    # Tab Includes (included + not included + optional + what to take → un tab o split)
    inc_chunk = slice_between(html, "includes", "prices")
    files["02-tab-includes-all.html"] = clean_for_ckeditor(inc_chunk)
    files["02a-included-only.html"] = extract_includes_sub(inc_chunk, "What's Included")
    files["02b-not-included.html"] = extract_includes_sub(inc_chunk, "What's Not Included")
    files["02c-what-to-bring.html"] = extract_includes_sub(inc_chunk, "What to Take")

    # Tab Pricing
    price_chunk = slice_between(html, "prices", "reviews")
    files["03-tab-pricing.html"] = clean_for_ckeditor(price_chunk)

    # Instrucciones
    readme = f"""# Pegar en Drupal — {slug}

**WP live:** {url}

## Orden en Add product → tab Content

| Archivo | Campo Drupal |
|---|---|
| `00-description.html` | **Description** (editor principal) |
| `01-tab-itinerary.html` | Tab label: `Itinerary` |
| `02-tab-includes-all.html` | Tab label: `Includes` (todo junto) |
| `03-tab-pricing.html` | Tab label: `Pricing` |

Opcional: separar Includes en tabs extra con 02a/02b/02c.

## Cómo pegar

1. Abre el `.html` en un editor de texto (VS Code / Cursor).
2. Copia TODO el contenido.
3. En Drupal CKEditor → botón **Source** (</>).
4. Pega el HTML → Save source → vuelve a visual.

SEO title/meta: ver `../{slug}.md` o `TOURS-SEO-CLIPBOARD.md`.
"""
    (out_dir / "LEER-PRIMERO.md").write_text(readme, encoding="utf-8")

    for name, content in files.items():
        path = out_dir / name
        path.write_text(content if content else "<!-- vacío en WP — revisar live -->", encoding="utf-8")

    return {
        "slug": slug,
        "url": url,
        "out": str(out_dir.relative_to(ROOT)),
        "bytes": {k: len(v) for k, v in files.items()},
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug")
    args = ap.parse_args()

    rows = list(csv.DictReader(open(TOURS_CSV, encoding="utf-8")))
    if args.slug:
        rows = [r for r in rows if r["Slug"] == args.slug]
        if not rows:
            sys.exit(f"Slug no encontrado: {args.slug}")

    results = []
    errors = []
    for row in rows:
        slug = row["Slug"]
        url = row["URL"]
        print(f"HTML tabs: {slug}...", file=sys.stderr)
        try:
            results.append(export_slug(slug, url))
        except Exception as e:
            errors.append({"slug": slug, "error": str(e)})
            print(f"  ERROR: {e}", file=sys.stderr)

    manifest = OUT_BASE / "html-tabs-manifest.json"
    manifest.write_text(
        json.dumps(
            {"date": date.today().isoformat(), "ok": results, "errors": errors},
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    print(f"OK {len(results)} tours → drupal-paste/ ({len(errors)} errores)", file=sys.stderr)


if __name__ == "__main__":
    main()
