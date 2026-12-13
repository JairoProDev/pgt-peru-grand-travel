#!/usr/bin/env python3
"""
Estado del lote Jairo (18 tours) — progreso local + opcional live Drupal.

Uso:
  python3 03-seo/scripts/status-tours-jairo.py
  python3 03-seo/scripts/status-tours-jairo.py --live          # HTTP + imgs en staging
  python3 03-seo/scripts/status-tours-jairo.py --live --json   # salida JSON
  python3 03-seo/scripts/status-tours-jairo.py --slug=humantay-lake-full-day

También:
  npm run status:tours
  npm run status:tours:live
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACK_ROOT = ROOT / "03-seo/datos/wp-export-tours-jairo"
BASE = "http://147.135.114.64"
LOGS = [
    Path("/tmp/media-upload.log"),
    Path("/tmp/batch-v7b-update.log"),
    Path("/tmp/batch-v7-update.log"),
    Path("/tmp/batch-v6-update.log"),
    Path("/tmp/pgt-import/v6-batch.log"),
]


def load_pack(slug: str) -> dict:
    p = PACK_ROOT / slug / "drupal-pack.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def load_ready(slug: str) -> dict:
    p = PACK_ROOT / slug / "media-ready.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def html_version(slug: str) -> str:
    overview = PACK_ROOT / slug / "drupal-paste/clean/01-tab-overview.html"
    if not overview.exists():
        return "—"
    m = re.search(r'data-pgt="([^"]+)"', overview.read_text(encoding="utf-8", errors="ignore")[:500])
    return m.group(1) if m else "?"


def count_assets(slug: str) -> tuple[int, int]:
    assets = PACK_ROOT / slug / "assets"
    ready = assets / "ready"
    exts = {".jpg", ".jpeg", ".png", ".webp"}
    n_assets = 0
    if assets.exists():
        n_assets = sum(1 for f in assets.iterdir() if f.is_file() and f.suffix.lower() in exts)
    n_ready = 0
    if ready.exists():
        n_ready = sum(1 for f in ready.iterdir() if f.is_file() and f.suffix.lower() in exts)
    return n_assets, n_ready


def probe_live(slug: str, timeout: float = 12.0) -> dict:
    url = f"{BASE}/tour/{slug}"
    out = {"http": None, "live_imgs": 0, "empty_alt": 0, "badges_ul": False, "page_not_found": False}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "PGT-status/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            out["http"] = resp.status
            html = resp.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        out["http"] = e.code
        html = e.read().decode("utf-8", "ignore") if e.fp else ""
    except Exception as e:
        out["http"] = f"ERR:{type(e).__name__}"
        return out

    if re.search(r"Page not found|404 Not Found", html, re.I):
        out["page_not_found"] = True
    # tour images only (exclude logos/icons/flags)
    imgs = re.findall(r"<img[^>]+>", html, re.I)
    tour_imgs = []
    for tag in imgs:
        if not re.search(r"sites/default/files", tag, re.I):
            continue
        if re.search(r"logo|icon|flag|language", tag, re.I):
            continue
        tour_imgs.append(tag)
    out["live_imgs"] = len(tour_imgs)
    out["empty_alt"] = sum(1 for t in tour_imgs if re.search(r'alt=""|alt=\'\'', t))
    out["badges_ul"] = bool(re.search(r'class="pgt-badges"', html) and re.search(r"<li[^>]*pgt-badge", html))
    return out


def batch_progress() -> dict:
    """Parse newest import log for saved/FAIL counts and current slug."""
    info = {"log": None, "saved": 0, "fail": 0, "current": None, "flood_wait": False, "mtime": None}
    newest = None
    for log in LOGS:
        if log.exists():
            if newest is None or log.stat().st_mtime > newest.stat().st_mtime:
                newest = log
    if not newest:
        return info
    info["log"] = str(newest)
    info["mtime"] = datetime.fromtimestamp(newest.stat().st_mtime).strftime("%H:%M:%S")
    text = newest.read_text(encoding="utf-8", errors="ignore")
    info["saved"] = len(re.findall(r"^saved →", text, re.M))
    info["fail"] = len(re.findall(r"^FAIL ", text, re.M))
    slugs = re.findall(r"^=== ([a-z0-9\-]+) ===", text, re.M)
    if slugs:
        info["current"] = slugs[-1]
    info["flood_wait"] = "Flood control" in text.split("===")[-1] if "===" in text else "Flood control" in text[-800:]
    return info


def list_slugs(only: str | None = None) -> list[str]:
    slugs = sorted(
        d.name
        for d in PACK_ROOT.iterdir()
        if d.is_dir() and (d / "drupal-pack.json").exists() and not d.name.startswith("_")
    )
    if only:
        return [s for s in slugs if s == only]
    return slugs


def row_local(slug: str) -> dict:
    pack = load_pack(slug)
    ready = load_ready(slug)
    media = pack.get("media") or {}
    gallery = media.get("gallery") or []
    local_in_pack = sum(1 for g in gallery if g.get("local_file") and (PACK_ROOT / slug / g["local_file"]).exists())
    n_assets, n_ready = count_assets(slug)
    price = (pack.get("commerce") or {}).get("price") or (pack.get("commerce") or {}).get("price_usd")
    return {
        "slug": slug,
        "title": (pack.get("content") or {}).get("product_title") or slug,
        "product_id": pack.get("product_id"),
        "drupal_status": pack.get("drupal_status"),
        "html_v": html_version(slug),
        "pack_gallery": len(gallery),
        "pack_local": local_in_pack,
        "assets": n_assets,
        "ready": n_ready if n_ready else ready.get("count") or 0,
        "ready_kb": round(sum(x.get("bytes", 0) for x in (ready.get("gallery") or [])) / 1024) if ready else 0,
        "price": price,
        "alias": (pack.get("path") or {}).get("alias") or f"/tour/{slug}",
    }


def fmt_table(rows: list[dict], live: bool) -> str:
    headers = ["#", "ID", "ready", "pack", "assets"]
    if live:
        headers += ["HTTP", "live", "alt∅", "badge"]
    headers += ["HTML", "slug"]

    lines = []
    lines.append("  ".join(f"{h:>6}" if h not in ("slug", "HTML") else (f"{h:<28}" if h == "slug" else f"{h:<22}") for h in headers))
    lines.append("-" * (90 + (28 if live else 0)))

    ok200 = 0
    ready_ok = 0
    live_ok = 0
    for i, r in enumerate(rows, 1):
        cells = [
            f"{i:>6}",
            f"{str(r.get('product_id') or '—'):>6}",
            f"{r['ready']:>6}",
            f"{r['pack_local']}/{r['pack_gallery']}".rjust(6),
            f"{r['assets']:>6}",
        ]
        if live:
            http = r.get("http")
            pnf = r.get("page_not_found")
            http_s = "404!" if pnf else str(http)
            if http == 200 and not pnf:
                ok200 += 1
            if (r.get("live_imgs") or 0) >= 4:
                live_ok += 1
            cells += [
                f"{http_s:>6}",
                f"{r.get('live_imgs', 0):>6}",
                f"{r.get('empty_alt', 0):>6}",
                f"{'UL' if r.get('badges_ul') else '—':>6}",
            ]
        if r["ready"] >= 4:
            ready_ok += 1
        cells += [
            f"{(r.get('html_v') or '—')[:22]:<22}",
            f"{r['slug']:<28}",
        ]
        lines.append("  ".join(cells))

    lines.append("")
    lines.append(f"Totales: {len(rows)} tours | ready≥4: {ready_ok}/{len(rows)} | sum ready imgs: {sum(r['ready'] for r in rows)}")
    if live:
        lines.append(f"Live: HTTP 200 sin 404: {ok200}/{len(rows)} | live imgs≥4: {live_ok}/{len(rows)}")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="Estado lote tours Jairo → Drupal")
    ap.add_argument("--live", action="store_true", help="Consultar staging (HTTP + imgs)")
    ap.add_argument("--json", action="store_true", help="Salida JSON")
    ap.add_argument("--slug", help="Solo un tour")
    ap.add_argument("--base", default=BASE, help="Base Drupal staging")
    args = ap.parse_args()
    base = args.base.rstrip("/")

    slugs = list_slugs(args.slug)
    if not slugs:
        print("No packs found", file=sys.stderr)
        return 1

    rows = [row_local(s) for s in slugs]

    if args.live:
        def _probe(slug: str) -> dict:
            url = f"{base}/tour/{slug}"
            out = {"http": None, "live_imgs": 0, "empty_alt": 0, "badges_ul": False, "page_not_found": False}
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "PGT-status/1.0"})
                with urllib.request.urlopen(req, timeout=12.0) as resp:
                    out["http"] = resp.status
                    html = resp.read().decode("utf-8", "ignore")
            except urllib.error.HTTPError as e:
                out["http"] = e.code
                html = e.read().decode("utf-8", "ignore") if e.fp else ""
            except Exception as e:
                out["http"] = f"ERR:{type(e).__name__}"
                return out
            if re.search(r"Page not found|404 Not Found", html, re.I):
                out["page_not_found"] = True
            imgs = re.findall(r"<img[^>]+>", html, re.I)
            tour_imgs = [
                t
                for t in imgs
                if re.search(r"sites/default/files", t, re.I) and not re.search(r"logo|icon|flag|language", t, re.I)
            ]
            out["live_imgs"] = len(tour_imgs)
            out["empty_alt"] = sum(1 for t in tour_imgs if re.search(r'alt=""|alt=\'\'', t))
            out["badges_ul"] = bool(re.search(r'class="pgt-badges"', html) and re.search(r"<li[^>]*pgt-badge", html))
            return out

        with ThreadPoolExecutor(max_workers=8) as ex:
            futs = {ex.submit(_probe, r["slug"]): r for r in rows}
            for fut in as_completed(futs):
                r = futs[fut]
                r.update(fut.result())

    batch = batch_progress()

    if args.json:
        print(json.dumps({"generated": datetime.now().isoformat(timespec="seconds"), "batch": batch, "tours": rows}, ensure_ascii=False, indent=2))
        return 0

    print(f"PGT tours Jairo — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Staging: {base}")
    print()
    if batch.get("log"):
        flood = " | FLOOD WAIT" if batch.get("flood_wait") else ""
        print(f"Batch log: {batch['log']} (mtime {batch['mtime']})")
        print(f"  saved={batch['saved']} fail={batch['fail']} current={batch.get('current') or '—'}{flood}")
        print()
    print(fmt_table(rows, live=args.live))
    print()
    print_friendly_summary(rows, batch, live=args.live)
    return 0


def print_friendly_summary(rows: list[dict], batch: dict, live: bool) -> None:
    n = len(rows)
    ready_ok = sum(1 for r in rows if r.get("ready", 0) >= 4)
    sum_ready = sum(r.get("ready", 0) for r in rows)
    thin = [r["slug"] for r in rows if r.get("ready", 0) < 4]

    print("=" * 72)
    print("RESUMEN EN CRUDO (para entender el avance)")
    print("=" * 72)
    print()
    print("1) CONTENIDO DE TEXTO (tabs, badges, meta, URL)")
    if live:
        ok200 = sum(1 for r in rows if r.get("http") == 200 and not r.get("page_not_found"))
        badge_ok = sum(1 for r in rows if r.get("badges_ul"))
        print(f"   • Páginas que abren bien (sin 404): {ok200}/{n}")
        print(f"   • Tours con badges bien formados:     {badge_ok}/{n}")
        if ok200 == n:
            print("   → Esto YA está listo para mostrar: ninguno da Page not found.")
        else:
            bad = [r["slug"] for r in rows if r.get("http") != 200 or r.get("page_not_found")]
            print(f"   → Aún fallan: {', '.join(bad) or '—'}")
    else:
        print("   • Corre con --live para ver si staging responde 200 / 404.")
        print("   • Ejemplo: python3 03-seo/scripts/status-tours-jairo.py --live")
    print()

    print("2) FOTOS PREPARADAS EN TU PC (aún no = publicadas en Drupal)")
    print(f"   • Tours con ≥4 fotos listas: {ready_ok}/{n}")
    print(f"   • Total fotos listas (ready): {sum_ready}")
    if thin:
        print(f"   • Tours flojos de fotos locales: {', '.join(thin)}")
    else:
        print("   → Material local OK. Falta SUBIRLAS a Drupal (Media Library).")
    print()

    if live:
        live_ok = sum(1 for r in rows if (r.get("live_imgs") or 0) >= 4)
        live_weak = [r["slug"] for r in rows if (r.get("live_imgs") or 0) < 4]
        print("3) FOTOS YA VISIBLES EN STAGING (lo que ve el navegador)")
        print(f"   • Tours con galería decente (≥4 imgs): {live_ok}/{n}")
        if live_weak:
            print(f"   • Todavía con pocas fotos en web: {len(live_weak)}/{n}")
            print("     (casi todos tienen 1 foto; Humantay suele ser la excepción)")
            print("   → Este es el trabajo QUE FALTA para la demo de mañana.")
        else:
            print("   → Galerías publicadas: listo para la demo visual.")
        print()

    print("4) QUÉ ESTÁ CORRIENDO AHORA (batch automático)")
    if batch.get("log"):
        print(f"   • Log: {batch['log']} (última escritura {batch.get('mtime')})")
        print(f"   • Guardados en este batch: {batch.get('saved', 0)} | fallos: {batch.get('fail', 0)}")
        print(f"   • Tour actual: {batch.get('current') or '—'}")
        if batch.get("flood_wait"):
            print("   • Estado: Drupal pidió esperar ~5 min (flood control). Es normal.")
            print("     No está colgado: entre cada guardado el servidor obliga a pausar.")
        print("   • Ver en vivo:  tail -f " + str(batch["log"]))
    else:
        print("   • No hay batch de import activo en /tmp right now.")
    print()

    print("5) COLUMNAS DE LA TABLA (diccionario rápido)")
    print("   • ID      = número del producto en Drupal")
    print("   • ready   = fotos JPEG optimizadas listas en tu PC (assets/ready)")
    print("   • pack    = fotos del pack WP ya bajadas / total del pack")
    print("   • assets  = archivos de imagen en la carpeta del tour")
    if live:
        print("   • HTTP    = código de la URL /tour/... (200 = OK, 404 = malo)")
        print("   • live    = cuántas fotos se ven YA en la página de staging")
        print("   • alt∅    = fotos sin texto Alt (malo para SEO de imágenes)")
        print("   • badge   = UL = badges del overview bien separados")
    print("   • HTML    = versión del contenido limpio pegado")
    print()

    print("6) ¿QUÉ TE TOCA A TI?")
    print("   • Nada urgente de clic manual ahora: el agente/scripts suben contenido.")
    print("   • Para monitorear:  python3 03-seo/scripts/status-tours-jairo.py --live")
    print("   • Presentación mañana (ya escrita):")
    print("       mi-carrera/PRESENTACION-4SEP-TOURS-SEO-GEO.md")
    print("       mi-carrera/PRESENTACION-4SEP-ONEPAGER-CLEVER.md")
    print("       mi-carrera/CHECKLIST-SEO-CAPAS.md")
    print("   • Si el login de Drupal caduca, avísame o exporta de nuevo usuario/clave.")
    print("   • Einel: pedir CSS global del theme (tour-maestro-styles.css) cuando puedas.")
    print()
    print("Meta demo mañana: 18/18 sin 404 + galería con varias fotos + Alt/Name/Title.")
    print("=" * 72)


if __name__ == "__main__":
    raise SystemExit(main())
