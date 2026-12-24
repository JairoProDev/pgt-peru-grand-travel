#!/usr/bin/env node
/**
 * Prepare SEO-ready gallery images for Drupal Media Library.
 * - Filters WP noise / unrelated promos
 * - Resizes ≤1600px, JPEG q82 (Drupal upload accepts jpeg/png/gif; webp often blocked)
 * - Writes assets/ready/*.jpg + media-ready.json (name, alt, title)
 *
 * Usage: node 03-seo/scripts/optimize-tour-images.mjs [--slug=humantay-lake-full-day]
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import sharp from 'sharp';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '../..');
const PACK_ROOT = path.join(ROOT, '03-seo/datos/wp-export-tours-jairo');
const TARGET = 6; // featured + 5 gallery (sweet spot: conversion + LCP)

const NOISE = [
  /wedding/i,
  /andean-wedding/i,
  /related/i,
  /promo/i,
  /banner/i,
  /logo/i,
  /icon/i,
  /300x\d+/i,
  /sidebar/i,
];

const args = Object.fromEntries(
  process.argv.slice(2).map((a) => {
    const [k, v] = a.replace(/^--/, '').split('=');
    return [k, v ?? true];
  }),
);
const only = args.slug ? [].concat(args.slug) : null;

function slugify(s) {
  return String(s || '')
    .toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-|-$/g, '')
    .slice(0, 72);
}

function isRelevant(filename, slug, title) {
  if (NOISE.some((re) => re.test(filename))) return false;
  const tokens = slug.split('-').filter((t) => t.length > 3);
  const blob = `${filename} ${title}`.toLowerCase();
  // Keep if shares a meaningful token with slug OR looks like destination photo
  if (tokens.some((t) => blob.includes(t))) return true;
  if (/machu|cusco|cusco|salkantay|humantay|rainbow|maras|moray|inca|trek|lake|valley|choque|qeswa|planet|amazon|lima|sacred/i.test(filename))
    return true;
  return false;
}

function buildAlt(title, place, role, idx, hint) {
  const where = place || 'Cusco, Peru';
  if (role === 'featured') {
    return `${title} — scenic view in ${where} | Peru Grand Travel`;
  }
  const hintClean = hint
    ? hint.replace(/[-_]/g, ' ').replace(/\.(jpe?g|png|webp)$/i, '').trim()
    : `tour photo ${idx}`;
  return `${hintClean} on the ${title} experience in ${where}`;
}

function buildTitle(title, role, idx) {
  return role === 'featured' ? title : `${title} — photo ${idx}`;
}

async function optimizeOne(src, dest, maxW = 1600) {
  await sharp(src)
    .rotate()
    .resize({ width: maxW, height: 1200, fit: 'inside', withoutEnlargement: true })
    .jpeg({ quality: 82, mozjpeg: true, progressive: true })
    .toFile(dest);
  const meta = await sharp(dest).metadata();
  return { bytes: fs.statSync(dest).size, width: meta.width, height: meta.height };
}

async function processSlug(slug) {
  const dir = path.join(PACK_ROOT, slug);
  const packPath = path.join(dir, 'drupal-pack.json');
  if (!fs.existsSync(packPath)) throw new Error(`no pack ${slug}`);
  const pack = JSON.parse(fs.readFileSync(packPath, 'utf8'));
  const title = pack.content?.product_title || slug;
  const place = pack.meta?.advanced?.geo_placename || 'Cusco, Peru';
  const gallery = pack.media?.gallery || [];

  const candidates = [];
  const pushCand = (src, relevance, hint, role) => {
    if (!src || !fs.existsSync(src)) return;
    const fn = path.basename(src);
    if (NOISE.some((re) => re.test(fn))) return;
    if (/700x500|300x\d+/i.test(fn)) return;
    if (candidates.some((c) => c.src === src)) return;
    candidates.push({ src, relevance: relevance || 0, hint: hint || path.parse(fn).name, role: role || 'gallery' });
  };

  // 1) Trust pack gallery scoring (already WP-filtered for this tour)
  for (const g of gallery) {
    let local = g.local_file ? path.join(dir, g.local_file) : null;
    if ((!local || !fs.existsSync(local)) && g.filename) {
      const guess = path.join(dir, 'assets', g.filename);
      if (fs.existsSync(guess)) local = guess;
    }
    if (!local || !fs.existsSync(local)) continue;
    const rel = g.relevance ?? 0;
    if (rel < 30 && g.role !== 'featured') continue; // keep mid-relevance tour photos
    pushCand(local, rel || (g.role === 'featured' ? 1000 : 50), path.parse(local).name, g.role);
  }

  // 2) Fill from assets only with strong slug-token match
  {
    const assets = path.join(dir, 'assets');
    const slugTokens = slug.split('-').filter((t) => t.length > 3 && !['days', 'full', 'tour', 'the', 'and', 'from', 'with'].includes(t));
    if (fs.existsSync(assets)) {
      for (const fn of fs.readdirSync(assets)) {
        if (!/\.(jpe?g|png|webp)$/i.test(fn)) continue;
        const low = fn.toLowerCase();
        if (!slugTokens.some((t) => low.includes(t))) continue;
        pushCand(path.join(assets, fn), 45, path.parse(fn).name, 'gallery');
      }
    }
  }

  candidates.sort((a, b) => b.relevance - a.relevance);
  // Dedupe by file size+name stem
  const seen = new Set();
  const unique = [];
  for (const c of candidates) {
    const key = `${path.parse(c.src).name.replace(/[-_]\d+$/, '')}:${fs.statSync(c.src).size}`;
    if (seen.has(key)) continue;
    seen.add(key);
    unique.push(c);
  }

  const picked = unique.slice(0, TARGET);
  const outDir = path.join(dir, 'assets', 'ready');
  fs.mkdirSync(outDir, { recursive: true });
  // clean previous ready set
  for (const f of fs.readdirSync(outDir)) {
    if (/\.(jpe?g|png|webp)$/i.test(f)) fs.unlinkSync(path.join(outDir, f));
  }

  const items = [];
  for (let i = 0; i < picked.length; i++) {
    const c = picked[i];
    const role = i === 0 ? 'featured' : 'gallery';
    const base = slugify(`${slug}-${role === 'featured' ? 'hero' : `gallery-${i}`}-${c.hint}`).slice(0, 80);
    const filename = `${base}.jpg`;
    const dest = path.join(outDir, filename);
    const info = await optimizeOne(c.src, dest);
    const name = role === 'featured' ? `${title} — hero` : `${title} — ${c.hint}`.slice(0, 120);
    items.push({
      role,
      path: dest,
      relative: `assets/ready/${filename}`,
      filename,
      name,
      alt: buildAlt(title, place, role, i, c.hint),
      title: buildTitle(title, role, i),
      bytes: info.bytes,
      width: info.width,
      height: info.height,
    });
  }

  const manifest = {
    slug,
    title,
    place,
    generated: new Date().toISOString().slice(0, 10),
    target: TARGET,
    count: items.length,
    featured: items[0] || null,
    gallery: items,
    drupal_fields: {
      featured: 'field_anymerce_media',
      slider: 'field_prod_slid_med',
      brochure: 'field_prod_broch_med',
      media_entity: ['name', 'alt', 'title'],
    },
  };
  fs.writeFileSync(path.join(dir, 'media-ready.json'), JSON.stringify(manifest, null, 2));
  console.log(`OK ${slug}: ${items.length} images → assets/ready/ (${Math.round(items.reduce((s, x) => s + x.bytes, 0) / 1024)} KB total)`);
  return manifest;
}

const slugs = only
  || fs.readdirSync(PACK_ROOT).filter((d) => fs.existsSync(path.join(PACK_ROOT, d, 'drupal-pack.json')));

let ok = 0;
for (const slug of slugs) {
  try {
    await processSlug(slug);
    ok++;
  } catch (e) {
    console.error(`FAIL ${slug}:`, e.message);
  }
}
console.log(`\nDone: ${ok}/${slugs.length}`);
