#!/usr/bin/env node
/**
 * Upload optimized tour images into Drupal Media Library widgets.
 *
 * Fields: field_anymerce_media (hero) + field_prod_slid_med (slider)
 * Per file Drupal needs Alt + Title for Save to work.
 *
 *   node 03-seo/scripts/upload-tour-media-to-drupal.mjs --slug=wonder-of-peru-coast-andes-and-rainforest-13d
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

const slugList = [];
const args = {};
for (const a of process.argv.slice(2)) {
  const [k, v] = a.replace(/^--/, '').split('=');
  if (k === 'slug') slugList.push(v);
  else args[k] = v ?? true;
}
const HEADED = Boolean(args.headed);
const MAX_SLIDER = Number(args.max || 6);
const readJson = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));

async function ensureLogin(page) {
  await page.goto(`${BASE}/admin/anymerce/products`, { waitUntil: 'domcontentloaded', timeout: 60000 });
  if (!(await page.locator('text=Access denied').count()) && (await page.locator('table, h1').count())) return;

  const user = process.env.DRUPAL_USER || 'Jairo saul';
  const pass = process.env.DRUPAL_PASS;
  if (!pass) throw new Error('Need DRUPAL_PASS or valid storage');
  await page.context().clearCookies();
  await page.goto(`${BASE}/user/login`, { waitUntil: 'domcontentloaded' });
  await page.fill('#edit-name', user);
  await page.fill('#edit-pass', pass);
  const captcha = await page.locator('.captcha').first().textContent().catch(() => '');
  const m = String(captcha).match(/(\d+)\s*([+\-*/])\s*(\d+)/);
  if (m) {
    const a = Number(m[1]);
    const b = Number(m[3]);
    const ans = m[2] === '+' ? a + b : m[2] === '-' ? a - b : m[2] === '*' ? a * b : Math.floor(a / b);
    const cap = page.locator('input[name*="captcha"]').first();
    if (await cap.count()) await cap.fill(String(ans));
    console.log('CAPTCHA solved:', ans);
  }
  await page.mouse.move(120, 180);
  await page.waitForTimeout(600);
  await page.click('#edit-submit');
  await page.waitForTimeout(2500);
  await page.context().storageState({ path: STORAGE });
}

async function openMediaTab(page) {
  const tab = page.locator('.horizontal-tab-button a', { hasText: /Media and links/i });
  if (await tab.count()) await tab.click();
  await page.waitForTimeout(700);
}

async function clearField(page, fieldPrefix) {
  for (let i = 0; i < 12; i++) {
    const btn = page.locator(`input[name^="${fieldPrefix}-"][name$="-media-library-remove-button"]`).first();
    if (!(await btn.count())) break;
    await btn.click({ force: true });
    await page.waitForTimeout(1000);
  }
}

/** Upload one file: open modal already open → file → Alt/Title → Save → Insert if needed */
async function uploadOneFile(page, filePath, meta) {
  const dlg = page.locator('.ui-dialog.media-library-widget-modal');
  await dlg.waitFor({ state: 'visible', timeout: 15000 });

  const uploadLink = dlg.locator('a', { hasText: /^Upload$/i }).first();
  if (await uploadLink.count()) {
    await uploadLink.click();
    await page.waitForTimeout(1000);
  }

  const fileInput = dlg.locator('input[type="file"][name="files[upload][]"]');
  await fileInput.waitFor({ state: 'attached', timeout: 15000 });
  await fileInput.setInputFiles(filePath);
  await page.waitForTimeout(2500);

  const alt = dlg.locator('input[name*="[alt]"]').first();
  const title = dlg.locator('input[name*="[title]"]').first();
  if (await alt.count()) await alt.fill(String(meta.alt || meta.name || 'Tour photo').slice(0, 512));
  if (await title.count()) await title.fill(String(meta.title || meta.name || 'Tour photo').slice(0, 512));

  const saveBtn = dlg.locator('.ui-dialog-buttonset button', { hasText: /^Save$/ });

  for (let attempt = 0; attempt < 4; attempt++) {
    await saveBtn.click({ force: true });
    await page.waitForTimeout(3500);
    const body = (await dlg.innerText().catch(() => '')) || '';
    const flood = body.match(/wait\s+(\d+)\s+seconds/i);
    if (flood) {
      const sec = Number(flood[1]) + 5;
      console.log(`  media flood — waiting ${sec}s (attempt ${attempt + 1})`);
      await page.waitForTimeout(sec * 1000);
      continue;
    }
    break;
  }

  if (!(await dlg.isVisible().catch(() => false))) return true;

  const insert = dlg.locator('.ui-dialog-buttonset button', { hasText: /Insert selected/i });
  if (await insert.count()) {
    const stem = path.basename(filePath).replace(/\.[^.]+$/, '').slice(0, 35);
    const row = dlg.locator('.media-library-item', { hasText: stem }).first();
    if (await row.count()) {
      const box = row.locator('input[type="checkbox"]').first();
      if (await box.count()) await box.check({ force: true }).catch(() => {});
    }
    await insert.click({ force: true });
    await page.waitForTimeout(2500);
  }
  return true;
}

async function uploadToField(page, openButtonId, items, { clear = false, fieldPrefix, wrapperSel } = {}) {
  const results = [];
  if (!items.length) return results;
  if (clear && fieldPrefix) await clearField(page, fieldPrefix);

  const existing = items.filter((it) => fs.existsSync(it.path));
  if (!existing.length) return results;

  await page.locator(`#${openButtonId}`).click({ force: true });
  await page.waitForTimeout(2000);

  // Multi-file upload in ONE modal Save (one flood cycle)
  const dlg = page.locator('.ui-dialog.media-library-widget-modal');
  await dlg.waitFor({ state: 'visible', timeout: 15000 });
  const uploadLink = dlg.locator('a', { hasText: /^Upload$/i }).first();
  if (await uploadLink.count()) {
    await uploadLink.click();
    await page.waitForTimeout(1000);
  }
  await dlg.locator('input[type="file"][name="files[upload][]"]').setInputFiles(existing.map((it) => it.path));
  await page.waitForTimeout(4000);

  const altInputs = dlg.locator('input[name*="[alt]"]');
  const titleInputs = dlg.locator('input[name*="[title]"]');
  const n = await altInputs.count();
  for (let i = 0; i < n; i++) {
    const meta = existing[i] || existing[0];
    await altInputs.nth(i).fill(String(meta.alt || meta.name || 'Tour photo').slice(0, 512));
    if ((await titleInputs.count()) > i) {
      await titleInputs.nth(i).fill(String(meta.title || meta.name || 'Tour photo').slice(0, 512));
    }
  }

  const saveBtn = dlg.locator('.ui-dialog-buttonset button', { hasText: /^Save$/ });
  for (let attempt = 0; attempt < 5; attempt++) {
    await saveBtn.click({ force: true });
    await page.waitForTimeout(3500);
    const body = (await dlg.innerText().catch(() => '')) || '';
    const flood = body.match(/wait\s+(\d+)\s+seconds/i);
    if (flood) {
      const sec = Number(flood[1]) + 5;
      console.log(`  media flood — waiting ${sec}s`);
      await page.waitForTimeout(sec * 1000);
      continue;
    }
    break;
  }

  if (await dlg.isVisible().catch(() => false)) {
    const insert = dlg.locator('.ui-dialog-buttonset button', { hasText: /Insert selected/i });
    if (await insert.count()) {
      // select all checkboxes
      const boxes = dlg.locator('input[type="checkbox"][name^="media_library_select_form"]');
      const bn = await boxes.count();
      for (let i = 0; i < Math.min(bn, existing.length); i++) {
        await boxes.nth(i).check({ force: true }).catch(() => {});
      }
      await insert.click({ force: true });
      await page.waitForTimeout(2500);
    } else {
      await dlg.locator('button', { hasText: /^Close$/ }).click({ force: true }).catch(() => {});
      await page.keyboard.press('Escape').catch(() => {});
    }
  }

  const count = await page.locator(`${wrapperSel} .js-media-library-item`).count();
  console.log(`  attached ${count} → ${wrapperSel}`);
  for (const item of existing) results.push({ file: item.filename, ok: count > 0 });
  return results;
}

async function clickSave(page) {
  for (let attempt = 0; attempt < 4; attempt++) {
    const btn = page.locator('#edit-submit');
    await Promise.all([
      page.waitForNavigation({ waitUntil: 'domcontentloaded', timeout: 60000 }).catch(() => {}),
      btn.click({ force: true }),
    ]);
    await page.waitForTimeout(1500);
    const msg = (await page.locator('.messages, [role="contentinfo"]').allTextContents()).join('\n');
    const flood = msg.match(/wait\s+(\d+)\s+seconds/i) || /flood/i.test(msg);
    if (flood) {
      const sec = typeof flood === 'object' ? Number(flood[1]) + 5 : 305;
      console.log(`Flood control — waiting ${sec}s then retry save on same form…`);
      await page.waitForTimeout(sec * 1000);
      // Stay on edit form if still there; otherwise caller re-opens
      if (!page.url().includes('/edit')) {
        return { flood: true, msg };
      }
      continue;
    }
    return { flood: false, msg };
  }
  return { flood: true, msg: 'flood retries exhausted' };
}

async function uploadOne(page, slug) {
  const dir = path.join(PACK_ROOT, slug);
  const pack = readJson(path.join(dir, 'drupal-pack.json'));
  const ready = readJson(path.join(dir, 'media-ready.json'));
  const productId = pack.product_id;
  if (!productId) throw new Error(`No product_id for ${slug}`);

  console.log(`\n=== media ${slug} #${productId} (${ready.count} ready) ===`);
  const editUrl = `${BASE}/admin/anymerce/products/${productId}/edit`;
  await page.goto(editUrl, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await openMediaTab(page);

  const featured = ready.featured ? [ready.featured] : [];
  const rest = (ready.gallery || []).filter((g) => g.role !== 'featured').slice(0, Math.max(0, MAX_SLIDER - 1));
  const sliderAll = [...featured, ...rest].slice(0, MAX_SLIDER);

  await uploadToField(page, 'edit-field-anymerce-media-open-button', featured, {
    clear: true,
    fieldPrefix: 'field_anymerce_media',
    wrapperSel: '#edit-field-anymerce-media-wrapper',
  });
  await uploadToField(page, 'edit-field-prod-slid-med-open-button', sliderAll, {
    clear: true,
    fieldPrefix: 'field_prod_slid_med',
    wrapperSel: '#edit-field-prod-slid-med-wrapper',
  });

  const featCount = await page.locator('#edit-field-anymerce-media-wrapper .js-media-library-item').count();
  const slidCount = await page.locator('#edit-field-prod-slid-med-wrapper .js-media-library-item').count();
  console.log(`  widget counts featured=${featCount} slider=${slidCount}`);
  if (featCount + slidCount === 0) throw new Error('Media widgets still empty — not saving');

  let save = await clickSave(page);
  if (save.flood && !page.url().includes('/edit')) {
    await page.goto(editUrl, { waitUntil: 'domcontentloaded' });
    await openMediaTab(page);
    // Media may have been lost — re-attach quickly
    console.log('  re-attaching after flood redirect…');
    await uploadToField(page, 'edit-field-anymerce-media-open-button', featured, {
      clear: true,
      fieldPrefix: 'field_anymerce_media',
      wrapperSel: '#edit-field-anymerce-media-wrapper',
    });
    await uploadToField(page, 'edit-field-prod-slid-med-open-button', sliderAll, {
      clear: true,
      fieldPrefix: 'field_prod_slid_med',
      wrapperSel: '#edit-field-prod-slid-med-wrapper',
    });
    save = await clickSave(page);
  }
  console.log('saved media →', page.url());
  return { slug, product_id: productId, featured: featCount, slider: slidCount, msg: save.msg, ok: !save.flood || /updated/i.test(save.msg) };
}

async function main() {
  const slugs = slugList.length
    ? slugList
    : fs.readdirSync(PACK_ROOT).filter((d) => fs.existsSync(path.join(PACK_ROOT, d, 'media-ready.json')));

  const browser = await chromium.launch({ headless: !HEADED });
  const context = await browser.newContext(fs.existsSync(STORAGE) ? { storageState: STORAGE } : {});
  const page = await context.newPage();
  await ensureLogin(page);

  const results = [];
  for (const slug of slugs) {
    try {
      results.push(await uploadOne(page, slug));
      console.log('  pause 45s before next tour (flood)…');
      await page.waitForTimeout(45000);
    } catch (e) {
      console.error(`FAIL ${slug}:`, e.message);
      results.push({ slug, ok: false, error: e.message });
      await page.keyboard.press('Escape').catch(() => {});
      await page.waitForTimeout(10000);
    }
  }
  await context.storageState({ path: STORAGE }).catch(() => {});
  await browser.close();
  console.log('\n' + JSON.stringify(results, null, 2));
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
