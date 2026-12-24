#!/usr/bin/env node
/**
 * Import / update PGT tour Product in Drupal staging from drupal-pack.json + clean HTML.
 *
 * Usage:
 *   node 03-seo/scripts/import-tour-to-drupal.mjs --slug=humantay-lake-full-day
 *   node 03-seo/scripts/import-tour-to-drupal.mjs --slug=salkantay-trek-4-days --create --headed
 *   node 03-seo/scripts/import-tour-to-drupal.mjs --slug=humantay-lake-full-day --fix-alias
 *
 * Auth: DRUPAL_USER + DRUPAL_PASS, or .secrets/drupal-storage.json
 */

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '../..');
const PACK_ROOT = path.join(ROOT, '03-seo/datos/wp-export-tours-jairo');
const BASE = process.env.DRUPAL_BASE || 'http://147.135.114.64';
const STORAGE = process.env.DRUPAL_STORAGE || path.join(ROOT, '.secrets/drupal-storage.json');

const rawArgs = process.argv.slice(2);
const args = {};
const slugList = [];
for (const a of rawArgs) {
  const [k, v] = a.replace(/^--/, '').split('=');
  if (k === 'slug') slugList.push(v);
  else args[k] = v ?? true;
}
args.slug = slugList.length === 1 ? slugList[0] : slugList.length ? slugList : undefined;

const DRY = Boolean(args['dry-run']);
const CREATE = Boolean(args.create);
const HEADED = Boolean(args.headed);
const FIX_ALIAS = Boolean(args['fix-alias']);
const SKIP_MEDIA = Boolean(args['skip-media']);

const F = {
  title: 'title[0][value]',
  description: 'field_anymerce_description[0][value]',
  descriptionFormat: 'field_anymerce_description[0][format]',
  price: 'field_anymerce_price[0][value]',
  sku: 'field_anymerce_sku[0][value]',
  priceNote: 'field_prod_pxnote_txt[0][value]',
  metaTitle: 'field_prod_meta_tags[0][basic][title]',
  metaDesc: 'field_prod_meta_tags[0][basic][description]',
  metaAbstract: 'field_prod_meta_tags[0][basic][abstract]',
  metaKeywords: 'field_prod_meta_tags[0][basic][keywords]',
  geoRegion: 'field_prod_meta_tags[0][advanced][geo_region]',
  geoPlacename: 'field_prod_meta_tags[0][advanced][geo_placename]',
  geoPosition: 'field_prod_meta_tags[0][advanced][geo_position]',
  icbm: 'field_prod_meta_tags[0][advanced][icbm]',
  canonical: 'field_prod_meta_tags[0][advanced][canonical_url]',
  robotsIndex: 'field_prod_meta_tags[0][advanced][robots][index]',
  robotsFollow: 'field_prod_meta_tags[0][advanced][robots][follow]',
  maxSnippet: 'field_prod_meta_tags[0][advanced][max_snippet]',
  maxVideoPreview: 'field_prod_meta_tags[0][advanced][max_video_preview]',
  maxImagePreview: 'field_prod_meta_tags[0][advanced][max_image_preview]',
  pathauto: 'path[0][pathauto]',
  alias: 'path[0][alias]',
  tabLabel: (i) => `field_prod_tabs_parr[${i}][subform][field_pt_prod_tab_lab_txt][0][value]`,
  tabBody: (i) => `field_prod_tabs_parr[${i}][subform][field_pt_prod_tab_cont_txl][0][value]`,
  tabAdd: 'field_prod_tabs_parr_pt_prod_tab_add_more',
  detailRef: (i) => `field_prod_detail_parr[${i}][subform][field_pt_prod_detail_ref]`,
  detailTxt: (i) => `field_prod_detail_parr[${i}][subform][field_pt_prod_detail_txt][0][value]`,
  detailAdd: 'field_prod_detail_parr_pt_prod_detail_add_more',
};

const DETAIL_REF = {
  Duration: '84',
  Difficulty: '86',
  'Max altitude': '103',
  Distance: '104',
  Group: '105',
  'Tour type': '85',
  'Best season': '87',
  Language: '88',
};

// Prefer .ck.html (CKEditor-native, no <style>) — Einel: theme CSS, not inline.
// Fallback: .nostyle.html (classes, needs theme) → .html (inline <style>, legacy).
const TAB_FILES = [
  {
    label: 'Overview',
    files: ['01-tab-overview.ck.html', '01-tab-overview.nostyle.html', '01-tab-overview.html'],
  },
  {
    label: 'Itinerary',
    files: [
      '02-tab-itinerary.ck.html',
      '02-tab-itinerary.nostyle.html',
      '02-tab-itinerary.html',
      '01-tab-itinerary.html',
    ],
  },
  {
    label: 'Included',
    files: [
      '03-tab-included.ck.html',
      '03-tab-included.nostyle.html',
      '03-tab-included.html',
      '02-tab-includes.html',
      '02-tab-includes-all.html',
    ],
  },
  {
    label: 'Pricing',
    files: [
      '04-tab-pricing.ck.html',
      '04-tab-pricing.nostyle.html',
      '04-tab-pricing.html',
      '03-tab-pricing.html',
    ],
  },
  {
    label: 'What to Bring',
    files: [
      '05-tab-what-to-bring.ck.html',
      '05-tab-what-to-bring.nostyle.html',
      '05-tab-what-to-bring.html',
      '02c-what-to-bring.html',
    ],
  },
];

function readJson(p) {
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

function readHtml(dir, names) {
  for (const name of names) {
    const p = path.join(dir, name);
    if (fs.existsSync(p)) return fs.readFileSync(p, 'utf8').trim();
  }
  return '';
}

function readPack(slug) {
  const packPath = path.join(PACK_ROOT, slug, 'drupal-pack.json');
  const legacyPath = path.join(PACK_ROOT, `${slug}.json`);
  if (!fs.existsSync(packPath) && !fs.existsSync(legacyPath)) {
    throw new Error(`Missing pack for ${slug}`);
  }

  const full = fs.existsSync(packPath) ? readJson(packPath) : null;
  const legacy = fs.existsSync(legacyPath) ? readJson(legacyPath) : {};

  const cleanDir = path.join(PACK_ROOT, slug, 'drupal-paste', 'clean');
  const pasteDir = fs.existsSync(cleanDir)
    ? cleanDir
    : path.join(PACK_ROOT, slug, 'drupal-paste');

  const description =
    readHtml(pasteDir, ['00-description.html']) ||
    `<p>${full?.content?.product_title || legacy.title || slug}</p>`;

  const tabs = TAB_FILES.map(({ label, files }) => ({
    label,
    html: readHtml(pasteDir, files),
  })).filter((t) => t.html);

  const commerce = full?.commerce || {};
  const metaBasic = full?.meta?.basic || {};
  const metaAdv = full?.meta?.advanced || {};
  const classification = full?.classification || {};

  return {
    slug,
    title: decodeEntities(full?.content?.product_title || legacy.title),
    seo_title: decodeEntities(metaBasic.title || legacy.seo_title),
    meta_description: metaBasic.description || legacy.meta_description,
    meta_abstract: metaBasic.abstract || metaBasic.description || legacy.meta_description,
    keyword: metaBasic.keywords || legacy.keyword || '',
    alias: full?.path?.alias || `/tour/${slug}`,
    price: String(commerce.price_usd || legacy.price_from_usd || '').replace(/[^0-9.]/g, ''),
    price_note: commerce.price_display_note || 'per person',
    sku: commerce.sku || slug,
    description,
    tabs,
    tripDetails: classification.trip_details || [],
    taxonomies: classification.taxonomies || ['Peru', 'Cusco'],
    classification,
    meta_advanced: metaAdv,
    media: full?.media || {},
    product_id: full?.product_id || legacy.product_id || null,
    gallery_local: (full?.media?.gallery || [])
      .map((g) => g.local_file)
      .filter(Boolean)
      .map((rel) => path.join(PACK_ROOT, slug, rel)),
  };
}

function listSlugs() {
  return fs
    .readdirSync(PACK_ROOT)
    .filter((f) => f.endsWith('.json') && !f.includes('manifest') && !f.includes('html-tabs') && !f.includes('MIGRATION'))
    .map((f) => f.replace(/\.json$/, ''))
    .filter((slug) => fs.existsSync(path.join(PACK_ROOT, slug, 'drupal-pack.json')));
}

/** Solve Drupal Math CAPTCHA: "Math question (6 + 4 =)" → 10 */
async function solveMathCaptcha(page) {
  const answer = await page.evaluate(() => {
    const blob = document.body?.innerText || '';
    const m =
      blob.match(/Math question\s*\((\d+)\s*([+\-*/×x])\s*(\d+)\s*=\)/i) ||
      blob.match(/(\d+)\s*([+\-*/×x])\s*(\d+)\s*=/);
    if (!m) return null;
    const a = Number(m[1]);
    const op = m[2];
    const b = Number(m[3]);
    if (op === '+') return a + b;
    if (op === '-') return a - b;
    if (op === '*' || op === '×' || op === 'x') return a * b;
    if (op === '/') return Math.floor(a / b);
    return null;
  });
  if (answer === null) {
    console.warn('CAPTCHA math not found — login may fail');
    return false;
  }
  const captchaInput = page.locator(
    'input[name*="captcha_response"], #edit-captcha-response, input[name*="captcha"][type="text"]',
  ).first();
  if (await captchaInput.count()) {
    await captchaInput.fill(String(answer));
    console.log(`CAPTCHA solved: ${answer}`);
    return true;
  }
  console.warn('CAPTCHA input not found');
  return false;
}

async function isLoggedIn(page) {
  const url = page.url();
  if (url.includes('/user/login')) return false;
  const denied = await page.locator('h1').filter({ hasText: /Access denied/i }).count();
  if (denied) return false;
  // Toolbar "Jairo" / admin chrome
  const toolbar = await page.locator('#toolbar-administration, .toolbar-bar, a[href*="/user/logout"]').count();
  return toolbar > 0;
}

async function ensureLogin(page) {
  await page.goto(`${BASE}/admin/anymerce/products`, { waitUntil: 'domcontentloaded', timeout: 30000 });
  if (await isLoggedIn(page)) {
    console.log('Already logged in');
    return;
  }

  console.log('Not authenticated (Access denied or login) → logging in…');
  // Stale cookies can make /user/login redirect to /user/N without the form
  await page.context().clearCookies();
  await page.goto(`${BASE}/user/login`, { waitUntil: 'networkidle', timeout: 45000 });

  if (!(await page.locator('#edit-name').count())) {
    console.log('Login form missing at', page.url(), '— retrying…');
    await page.goto(`${BASE}/user/login`, { waitUntil: 'domcontentloaded' });
  }
  await page.waitForSelector('#edit-name', { state: 'visible', timeout: 45000 });

  const user = process.env.DRUPAL_USER || 'Jairo saul';
  const pass = process.env.DRUPAL_PASS;
  if (!pass) {
    throw new Error('Not logged in. Set DRUPAL_PASS (and optionally DRUPAL_USER). CAPTCHA math is auto-solved.');
  }

  await page.fill('#edit-name', user);
  await page.fill('#edit-pass', pass);
  await solveMathCaptcha(page);

  // Antibot: nudge form so antibot_key gets set
  await page.mouse.move(120, 180);
  await page.waitForTimeout(800);
  await page.click('#edit-submit');
  await page.waitForTimeout(3000);

  if (page.url().includes('/user/login')) {
    const err = await page.locator('.messages--error, .messages-error, .form-item--error-message').first().innerText().catch(() => '');
    throw new Error(`Login failed. Check username/password/CAPTCHA. ${err}`);
  }

  fs.mkdirSync(path.dirname(STORAGE), { recursive: true });
  await page.context().storageState({ path: STORAGE });
  console.log('Logged in as', user, '→ saved', STORAGE);

  await page.goto(`${BASE}/admin/anymerce/products`, { waitUntil: 'domcontentloaded' });
  if (!(await isLoggedIn(page))) {
    throw new Error('Login appeared to succeed but admin still Access denied');
  }
}

async function setInput(page, name, value) {
  if (value === undefined || value === null || value === '') return false;
  // Keep booleans as booleans — String(false) === "false" is truthy and breaks pathauto.
  const payload = typeof value === 'boolean' ? value : String(value);
  return page.evaluate(
    ({ name, value }) => {
      const el = document.querySelector(`[name="${name}"]`);
      if (!el) return false;
      if (el.type === 'checkbox') {
        const on = value === true || value === 1 || value === '1' || value === 'true';
        el.checked = on;
      } else {
        el.value = value;
      }
      el.dispatchEvent(new Event('input', { bubbles: true }));
      el.dispatchEvent(new Event('change', { bubbles: true }));
      return true;
    },
    { name, value: payload },
  );
}

async function setSelect(page, name, value) {
  if (!value) return false;
  return page.evaluate(
    ({ name, value }) => {
      const el = document.querySelector(`[name="${name}"]`);
      if (!el) return false;
      el.value = value;
      el.dispatchEvent(new Event('change', { bubbles: true }));
      return true;
    },
    { name, value: String(value) },
  );
}

async function setCkByTextareaName(page, name, html) {
  // Prefer writing the textarea (source) then syncing CK5 — large HTML + <style>
  // via setData alone has left the form unable to Save on staging.
  await page.evaluate(
    ({ name, html }) => {
      const ta = document.querySelector(`[name="${name}"]`);
      if (!ta) return { ok: false, reason: 'no-textarea' };
      ta.value = html;
      ta.dispatchEvent(new Event('input', { bubbles: true }));
      ta.dispatchEvent(new Event('change', { bubbles: true }));
      const wrap = ta.closest('.js-form-item, .form-item, .field--type-text-long, .form-textarea-wrapper') || ta.parentElement;
      const editable = wrap?.querySelector?.('.ck-editor__editable') || document.querySelector(`[name="${name}"]`)?.closest('.ck')?.querySelector('.ck-editor__editable');
      // Walk up for ck wrapper
      let el = ta.parentElement;
      let ckEditable = null;
      for (let i = 0; i < 8 && el; i++) {
        ckEditable = el.querySelector?.('.ck-editor__editable');
        if (ckEditable?.ckeditorInstance) break;
        el = el.parentElement;
      }
      if (ckEditable?.ckeditorInstance) {
        try {
          ckEditable.ckeditorInstance.setData(html);
        } catch (_) {
          /* textarea value still set for submit */
        }
      }
      return { ok: true };
    },
    { name, html },
  );
}

async function ajaxClick(page, name) {
  await page.evaluate((name) => {
    const btn = document.querySelector(`[name="${name}"]`);
    if (!btn) throw new Error(`Missing button ${name}`);
    const $ = window.jQuery;
    if ($) $(btn).trigger('mousedown').trigger('mouseup').trigger('click');
    else btn.click();
  }, name);
  await page.waitForTimeout(2500);
}

async function expandTabParagraphs(page, n) {
  // Collapsed paragraphs expose *_edit buttons but hide label/body inputs.
  // Counting labels alone looks like 0 tabs and wrongly triggers "Add more".
  for (let i = 0; i < n; i++) {
    const btn = page.locator(`[name="field_prod_tabs_parr_${i}_edit"]`);
    if (!(await btn.count())) continue;
    if (await btn.isDisabled().catch(() => true)) continue;
    await btn.click();
    await page.waitForTimeout(1600);
  }
}

async function ensureTabCount(page, n) {
  const editCount = await page.evaluate(
    () => document.querySelectorAll('[name^="field_prod_tabs_parr_"][name$="_edit"]').length,
  );
  if (editCount > 0) {
    await expandTabParagraphs(page, Math.max(n, editCount));
  }
  for (;;) {
    const count = await page.evaluate(
      () => document.querySelectorAll('input[name*="field_pt_prod_tab_lab_txt"]').length,
    );
    if (count >= n) return count;
    // Only add when there truly aren't enough paragraph items
    if (editCount >= n) {
      console.warn(`tab fields still hidden after expand (have ${count}, need ${n})`);
      return count;
    }
    await ajaxClick(page, F.tabAdd);
  }
}

function decodeEntities(s) {
  return String(s || '')
    .replace(/&#8217;/g, "'")
    .replace(/&#038;/g, '&')
    .replace(/&amp;/g, '&')
    .replace(/&apos;/g, "'")
    .replace(/&quot;/g, '"')
    .replace(/&#(\d+);/g, (_, n) => String.fromCharCode(Number(n)));
}

/** Map pack taxonomies / slug → Drupal Category + Destination labels to check */
function categoryLabelsFor(pack) {
  const blob = `${pack.slug} ${(pack.taxonomies || []).join(' ')} ${pack.title}`.toLowerCase();
  const cats = [];
  if (blob.includes('day tour') || blob.includes('full-day') || blob.includes('full day') || blob.includes('planetarium')) {
    cats.push('Day Tours');
  }
  if (blob.includes('trek') || blob.includes('salkantay') || blob.includes('choquequirao') || blob.includes('inca trail')) {
    cats.push('Trek');
  }
  if (blob.includes('salkantay')) cats.push('Salkantay');
  if (blob.includes('choquequirao')) cats.push('Choquequirao');
  if (blob.includes('luxury') || blob.includes('deluxe') || blob.includes('inkaterra')) cats.push('Luxury');
  if (blob.includes('machu') || blob.includes('picchu')) cats.push('Machu Picchu Tours');
  if ((pack.classification?.duration_days || 0) >= 5 || blob.includes('13d') || blob.includes('wonder') || blob.includes('package')) {
    cats.push('Packages');
  }
  if (!cats.length) cats.push('Day Tours');
  return [...new Set(cats)];
}

function destinationLabelsFor(pack) {
  const blob = `${pack.slug} ${(pack.taxonomies || []).join(' ')} ${pack.meta_advanced?.geo_placename || ''}`.toLowerCase();
  const dest = ['Peru'];
  if (blob.includes('cusco') || blob.includes('machu') || blob.includes('salkantay') || blob.includes('humantay') || blob.includes('qeswachaka') || blob.includes('planetarium') || blob.includes('maras')) {
    dest.push('Cusco');
  }
  if (blob.includes('amazon') || blob.includes('maldonado') || blob.includes('rainforest')) {
    dest.push('Amazon'); // may not exist — checkTaxonomy no-ops if missing
  }
  if (blob.includes('lima')) dest.push('Lima');
  return dest;
}

async function checkTaxonomy(page, labelText) {
  return page.evaluate((text) => {
    const lab = [...document.querySelectorAll('label')].find((l) => l.textContent.trim() === text);
    if (!lab) return false;
    const id = lab.getAttribute('for');
    const input = id ? document.getElementById(id) : lab.querySelector('input');
    if (input && !input.checked) {
      input.click();
      return true;
    }
    return Boolean(input?.checked);
  }, labelText);
}

async function ensureRequiredTaxonomies(page, pack) {
  const dests = destinationLabelsFor(pack);
  const cats = categoryLabelsFor(pack);
  const checked = [];
  for (const d of dests) {
    if (await checkTaxonomy(page, d)) checked.push(`dest:${d}`);
  }
  for (const c of cats) {
    if (await checkTaxonomy(page, c)) checked.push(`cat:${c}`);
  }
  // Hard requirement: at least one Category
  const anyCat = await page.evaluate(() =>
    [...document.querySelectorAll('input[name*="field_prod_cat_ref"]')].some((i) => i.checked),
  );
  if (!anyCat) {
    await checkTaxonomy(page, 'Day Tours');
    checked.push('cat:Day Tours(fallback)');
  }
  const anyDest = await page.evaluate(() =>
    [...document.querySelectorAll('input[name*="field_prod_dest_ref"]')].some((i) => i.checked),
  );
  if (!anyDest) {
    await checkTaxonomy(page, 'Peru');
    checked.push('dest:Peru(fallback)');
  }
  console.log('taxonomies checked:', checked.join(', ') || '(none new)');
}

async function fillMetaAdvanced(page, pack) {
  const adv = pack.meta_advanced || {};
  const robots = adv.robots || {};
  const fields = [
    [F.metaAbstract, pack.meta_abstract],
    [F.geoRegion, adv.geo_region],
    [F.geoPlacename, adv.geo_placename],
    [F.geoPosition, adv.geo_position],
    [F.icbm, adv.icbm],
    [F.canonical, adv.canonical || '[anymerce_product:url]'],
    [F.maxSnippet, adv.max_snippet ?? -1],
    [F.maxVideoPreview, adv.max_video_preview ?? -1],
    [F.maxImagePreview, adv.max_image_preview || 'large'],
  ];
  let filled = 0;
  for (const [name, val] of fields) {
    if (await setInput(page, name, val)) filled += 1;
  }
  if (robots.index !== undefined) await setInput(page, F.robotsIndex, robots.index ? 1 : 0);
  if (robots.follow !== undefined) await setInput(page, F.robotsFollow, robots.follow ? 1 : 0);
  return filled;
}

async function tryUploadMedia(page, pack) {
  if (SKIP_MEDIA || !pack.gallery_local?.length) return { uploaded: 0, skipped: true };

  const results = [];
  for (const filePath of pack.gallery_local.slice(0, 8)) {
    if (!fs.existsSync(filePath)) continue;
    const input = page.locator('input[type="file"][name*="media"], input[type="file"][name*="image"]').first();
    if (!(await input.count())) {
      return { uploaded: 0, note: 'no file input found on form' };
    }
    try {
      await input.setInputFiles(filePath);
      await page.waitForTimeout(2000);
      results.push(path.basename(filePath));
    } catch (e) {
      results.push({ file: path.basename(filePath), error: e.message });
    }
  }
  return { uploaded: results.length, files: results };
}

async function findProductEditUrl(page, pack) {
  if (pack.product_id) return `${BASE}/admin/anymerce/products/${pack.product_id}/edit`;
  // --create without product_id must never fuzzy-match a colleague's product
  if (CREATE) return `${BASE}/admin/anymerce/products/add/default`;

  await page.goto(`${BASE}/admin/anymerce/products`, { waitUntil: 'domcontentloaded' });

  // Search by distinctive title fragment only (avoid fuzzy slug false-positives)
  const searchKey = pack.title.replace(/SKY/gi, '').trim().slice(0, 40);
  const filter = page.locator('input[name="title"]').first();
  if (await filter.count()) {
    await filter.fill(searchKey);
    const submit = page.locator('input[name="op"][value="Filter"]').first();
    if (await submit.count()) {
      await submit.click();
      await page.waitForTimeout(1500);
    }
  }

  const href = await page.evaluate((title) => {
    const norm = (s) => s.toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
    const want = norm(title);
    // Require strong overlap with full title; reject loose "salkantay" hits
    for (const row of document.querySelectorAll('tr')) {
      const t = norm(row.textContent || '');
      const a = row.querySelector('a[href*="/edit"]');
      if (!a) continue;
      // Title appears as contiguous-ish phrase
      if (t.includes(want)) return a.href;
      // Or first 5 significant words all present in order-ish
      const words = want.split(' ').filter((w) => w.length > 2);
      if (words.length >= 4 && words.slice(0, 5).every((w) => t.includes(w))) return a.href;
    }
    return null;
  }, pack.title);

  if (href) return href.split('?')[0];
  if (CREATE) return `${BASE}/admin/anymerce/products/add/default`;
  throw new Error(`Product not found for "${pack.title}". Pass --create or set product_id.`);
}

async function importOne(page, slug) {
  const pack = readPack(slug);
  console.log(`\n=== ${slug} ===`);
  console.log(
    `title=${pack.title} price=${pack.price} tabs=${pack.tabs.length} geo=${pack.meta_advanced?.geo_placename || '—'}`,
  );

  const editUrl = await findProductEditUrl(page, pack);
  console.log('edit →', editUrl);
  if (DRY) return { slug, dry: true, editUrl, tabs: pack.tabs.map((t) => t.label) };

  await page.goto(editUrl, { waitUntil: 'domcontentloaded' });
  await page.waitForSelector(`[name="${F.title}"]`, { timeout: 20000 });

  await setInput(page, F.title, pack.title);
  await setInput(page, F.descriptionFormat, 'full_html');
  await setCkByTextareaName(page, F.description, pack.description);

  await setInput(page, F.price, pack.price);
  await setInput(page, F.sku, pack.sku);
  await setInput(page, F.priceNote, pack.price_note);

  await setInput(page, F.metaTitle, pack.seo_title);
  await setInput(page, F.metaDesc, pack.meta_description);
  if (pack.keyword) await setInput(page, F.metaKeywords, pack.keyword);
  const metaFilled = await fillMetaAdvanced(page, pack);
  console.log(`meta advanced fields set: ${metaFilled}`);

  // Soft path hint on create/update — aggressive pathauto bypass only in --fix-alias
  await page.evaluate(
    ({ pathauto, aliasName, alias }) => {
      const cb = document.querySelector(`[name="${pathauto}"]`);
      const a = document.querySelector(`[name="${aliasName}"]`);
      if (cb) {
        cb.checked = false;
        cb.dispatchEvent(new Event('change', { bubbles: true }));
      }
      if (a) {
        a.disabled = false;
        a.removeAttribute('disabled');
        a.value = alias;
      }
    },
    { pathauto: F.pathauto, aliasName: F.alias, alias: pack.alias },
  );

  await ensureTabCount(page, pack.tabs.length);
  for (let i = 0; i < pack.tabs.length; i++) {
    await setInput(page, F.tabLabel(i), pack.tabs[i].label);
    await setCkByTextareaName(page, F.tabBody(i), pack.tabs[i].html);
  }

  for (const tax of pack.taxonomies) {
    await checkTaxonomy(page, tax);
  }
  await ensureRequiredTaxonomies(page, pack);

  for (let i = 0; i < pack.tripDetails.length; i++) {
    const d = pack.tripDetails[i];
    const ref = DETAIL_REF[d.detail];
    if (!ref) continue;
    const exists = await page.locator(`[name="${F.detailRef(i)}"]`).count();
    if (!exists) await ajaxClick(page, F.detailAdd);
    await setInput(page, F.detailRef(i), ref);
    await setInput(page, F.detailTxt(i), d.value);
  }

  const mediaResult = await tryUploadMedia(page, pack);
  if (mediaResult.note) console.log('media:', mediaResult.note);

  // Close any modal overlay (media library / dialog) before save
  await page.evaluate(() => {
    document.querySelectorAll('.ui-widget-overlay, .ui-dialog .ui-dialog-titlebar-close').forEach((el) => {
      if (el.classList?.contains('ui-dialog-titlebar-close')) el.click();
      else el.remove();
    });
    document.querySelectorAll('.ui-dialog').forEach((el) => el.remove());
  });
  await page.waitForTimeout(300);

  async function readFormFeedback() {
    const msgs = await page.locator('.messages--status, .messages--error, .messages').allInnerTexts().catch(() => []);
    const joined = msgs.join('\n');
    if (joined.trim()) return joined;
    // Flood text sometimes sits outside .messages
    const body = await page.locator('body').innerText().catch(() => '');
    const m = body.match(/You cannot submit.*?wait \d+ seconds[^\n]*/i)
      || body.match(/wait \d+ seconds before[^\n]*/i)
      || body.match(/problem with your form submission[^\n]*/i);
    return m ? m[0] : '';
  }

  async function clickSave() {
    await page.evaluate(() => {
      document.querySelectorAll('.ui-widget-overlay, .ui-dialog').forEach((el) => el.remove());
    });
    const btn = page.locator('#edit-submit');
    await btn.scrollIntoViewIfNeeded().catch(() => {});
    await Promise.all([
      page
        .waitForFunction(
          () =>
            !location.href.includes('/edit') ||
            !!document.querySelector('.messages--status, .messages--error, .messages'),
          { timeout: 20000 },
        )
        .catch(() => null),
      btn.click({ force: true }).catch(() =>
        page.evaluate(() => document.querySelector('#edit-submit')?.click()),
      ),
    ]);
    await page.waitForTimeout(1500);
  }

  await clickSave();
  let msg = await readFormFeedback();
  // Drupal flood / honeypot: wait and retry (up to 2x)
  for (let retry = 0; retry < 2; retry++) {
    if (!(/wait \d+ seconds/i.test(msg) || /problem with your form submission/i.test(msg))) break;
    const secs = Number((msg.match(/wait (\d+) seconds/i) || [])[1] || 300);
    console.log(`Flood control — waiting ${secs}s then retry…`);
    await page.waitForTimeout((secs + 8) * 1000);
    // Re-open edit if redirected away without saving content
    if (!page.url().includes('/edit') && pack.product_id) {
      await page.goto(`${BASE}/admin/anymerce/products/${pack.product_id}/edit`, {
        waitUntil: 'domcontentloaded',
      });
    }
    await ensureRequiredTaxonomies(page, pack);
    await clickSave();
    msg = await readFormFeedback();
  }
  // Success often redirects to public alias — treat that + status as ok
  if (!msg && !page.url().includes('/edit')) {
    msg = await readFormFeedback();
  }

  const ok = /has been (created|updated)/i.test(msg);
  console.log(ok ? 'saved →' : 'FAILED →', page.url());
  console.log(msg.split('\n').slice(0, 3).join(' | ') || '(no status message)');

  // Resolve product id after create (redirect often goes to public alias, not /products/N)
  let productId = pack.product_id;
  const idMatch = page.url().match(/\/products\/(\d+)/);
  if (idMatch) productId = Number(idMatch[1]);
  if (!productId && ok) {
    productId = await resolveProductIdByTitle(page, pack.title);
  }
  if (productId) {
    pack.product_id = productId;
    // Alias pass only when creating or --fix-alias (extra saves trigger flood)
    if (ok && (CREATE || FIX_ALIAS)) {
      try {
        await forceAlias(page, productId, pack.alias);
      } catch (e) {
        console.warn('alias skip:', e.message);
      }
    }
    const packPath = path.join(PACK_ROOT, slug, 'drupal-pack.json');
    if (fs.existsSync(packPath)) {
      const pj = JSON.parse(fs.readFileSync(packPath, 'utf8'));
      pj.product_id = productId;
      pj.drupal_status = ok ? 'imported' : pj.drupal_status || 'pendiente';
      fs.writeFileSync(packPath, JSON.stringify(pj, null, 2) + '\n');
    }
    console.log(`product_id=${productId} alias=${pack.alias}`);
  }

  return { slug, alias: pack.alias, product_id: productId, media: mediaResult, msg, ok };
}

async function resolveProductIdByTitle(page, title) {
  await page.goto(`${BASE}/admin/anymerce/products`, { waitUntil: 'domcontentloaded' });
  const filter = page.locator('input[name="title"]').first();
  if (await filter.count()) {
    await filter.fill(title.slice(0, 40));
    const submit = page.locator('input[name="op"][value="Filter"]').first();
    if (await submit.count()) {
      await submit.click();
      await page.waitForTimeout(1500);
    }
  }
  return page.evaluate((title) => {
    const norm = (s) => s.toLowerCase().replace(/[^a-z0-9]+/g, ' ');
    const want = norm(title);
    for (const row of document.querySelectorAll('tr')) {
      if (!norm(row.textContent || '').includes(want.slice(0, 20))) continue;
      const a = row.querySelector('a[href*="/edit"]');
      const m = a?.href.match(/\/products\/(\d+)/);
      if (m) return Number(m[1]);
    }
    return null;
  }, title);
}

async function setPathAliasFields(page, alias) {
  // Staging pathauto widget re-checks itself after click/change. Bypass by
  // submitting pathauto=0 as a hidden input and writing the alias directly.
  await page.evaluate(
    ({ pathauto, aliasName, alias }) => {
      const form = document.querySelector('form');
      const cb = document.querySelector(`[name="${pathauto}"]`);
      if (cb) {
        cb.checked = false;
        cb.removeAttribute('checked');
        // Prevent checkbox "1" from winning over our hidden 0
        cb.name = `${pathauto}__disabled_ui`;
      }
      document.querySelectorAll(`input[type="hidden"][name="${pathauto}"]`).forEach((el) => el.remove());
      if (form) {
        const h = document.createElement('input');
        h.type = 'hidden';
        h.name = pathauto;
        h.value = '0';
        form.appendChild(h);
      }
      const a = document.querySelector(`[name="${aliasName}"]`) || document.getElementById('edit-path-0-alias');
      if (a) {
        a.removeAttribute('disabled');
        a.disabled = false;
        a.readOnly = false;
        a.value = alias;
      }
    },
    { pathauto: F.pathauto, aliasName: F.alias, alias },
  );
}

async function forceAlias(page, productId, alias) {
  for (let attempt = 0; attempt < 3; attempt++) {
    await page.goto(`${BASE}/admin/anymerce/products/${productId}/edit`, {
      waitUntil: 'domcontentloaded',
    });
    await page.waitForSelector(`[name="${F.title}"]`, { timeout: 20000 });
    await page.evaluate(() => {
      document.querySelectorAll('.ui-widget-overlay, .ui-dialog').forEach((el) => el.remove());
    });

    await setPathAliasFields(page, alias);
    await page.evaluate(() => document.querySelector('#edit-submit')?.click());
    await page.waitForTimeout(2500);
    const msg = await page
      .locator('.messages--status, .messages--error, .messages')
      .first()
      .innerText()
      .catch(() => '');
    const flood = msg.match(/wait (\d+) seconds/i);
    if (flood) {
      const secs = Number(flood[1]);
      console.log(`alias flood — wait ${secs}s`);
      await page.waitForTimeout((secs + 5) * 1000);
      continue;
    }

    // Re-open edit to verify alias stuck (redirect after save loses form state)
    await page.goto(`${BASE}/admin/anymerce/products/${productId}/edit`, {
      waitUntil: 'domcontentloaded',
    });
    await page.waitForSelector(`[name="${F.alias}"]`, { timeout: 15000 }).catch(() => null);
    const current = await page.inputValue(`[name="${F.alias}"]`).catch(() => '');
    const pathautoOn = await page.isChecked(`[name="${F.pathauto}"]`).catch(() => true);
    if (!pathautoOn && (current === alias || current === alias.replace(/^\//, ''))) {
      console.log('alias force: ok →', alias);
      return;
    }
    console.log(
      'alias force retry:',
      msg.split('\n').slice(0, 2).join(' | ') || `(got alias="${current}" pathauto=${pathautoOn})`,
    );
  }
  console.warn(`alias force: could not confirm ${alias} on product ${productId}`);
}

async function fixAliasOnly(page, slug) {
  const pack = readPack(slug);
  const productId = pack.product_id;
  if (!productId) throw new Error(`No product_id in pack for ${slug}`);
  console.log(`\n=== fix-alias ${slug} #${productId} → ${pack.alias} ===`);
  await forceAlias(page, productId, pack.alias);
  const url = `${BASE}${pack.alias}`;
  const code = await page.request.get(url).then((r) => r.status()).catch(() => 0);
  console.log(`verify ${code} ${url}`);
  return { slug, product_id: productId, alias: pack.alias, http: code };
}

async function main() {
  const slugs = args.all
    ? listSlugs()
    : Array.isArray(args.slug)
      ? args.slug
      : args.slug
        ? [String(args.slug)]
        : null;
  if (!slugs?.length) {
    console.error('Pass --slug=... (repeatable) or --all');
    process.exit(1);
  }
  console.log('Queue:', slugs.join(', '));

  const launchOpts = { headless: !HEADED };
  const contextOpts = {};
  if (fs.existsSync(STORAGE)) contextOpts.storageState = STORAGE;

  const browser = await chromium.launch(launchOpts);
  const context = await browser.newContext(contextOpts);
  const page = await context.newPage();

  try {
    await ensureLogin(page);
    const results = [];
    for (const slug of slugs) {
      try {
        results.push(
          FIX_ALIAS ? await fixAliasOnly(page, slug) : await importOne(page, slug),
        );
      } catch (e) {
        console.error(`FAIL ${slug}:`, e.message);
        results.push({ slug, error: e.message });
      }
    }
    console.log('\n--- summary ---');
    console.log(JSON.stringify(results, null, 2));
  } finally {
    await browser.close();
  }
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
