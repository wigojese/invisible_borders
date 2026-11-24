import { test, expect } from '@playwright/test';

// Release-readiness smoke tests exercise the compiled Vite preview.
// They intentionally assert that this remains a pilot, not a published Daily.
test.beforeEach(async ({ page }) => {
  await page.goto('/');
  await page.evaluate(() => localStorage.clear());
});

test('opening screen routes to the real five-round pilot, with release disclaimer', async ({ page }) => {
  await expect(page.getByRole('heading', { name: /world is divided/i })).toBeVisible();
  await page.getByRole('link', { name: /open the atlas/i }).click();
  await expect(page.getByRole('heading', { name: /the map has edges/i })).toBeVisible();
  await expect(page.getByText(/five-round pre-release pilot/i)).toBeVisible();
  await expect(page.getByText(/same test questions repeat/i)).toBeVisible();
  await expect(page.locator('.geo-roster-item')).toHaveCount(16);
});

test('claiming, locking, navigating, and recovering from reload', async ({ page }) => {
  await page.goto('/#/daily');
  const first = page.locator('.geo-roster-item').first();
  await expect(first).toBeVisible();
  await first.click();
  await expect(first).toHaveAttribute('aria-pressed', 'true');
  await page.reload();
  await expect(page.locator('.geo-roster-item').first()).toHaveAttribute('aria-pressed', 'true');
  await page.getByRole('button', { name: /lock the map/i }).click();
  await expect(page.getByRole('region', { name: 'Answer reveal' })).toBeVisible();
  await expect(page.locator('.geo-roster-item').first()).toBeDisabled();
  await page.reload();
  await expect(page.getByRole('region', { name: 'Answer reveal' })).toBeVisible();
  await page.getByRole('button', { name: /next round/i }).click();
  await expect(page.getByText('ROUND 2 / 5')).toBeVisible();
});

test('five skipped rounds produce a saved atlas; practice cannot overwrite it', async ({ page }) => {
  await page.goto('/#/daily');
  for (let i = 0; i < 5; i++) {
    await page.getByRole('button', { name: /skip \/ reveal without claims/i }).click();
    const reveal = page.getByRole('region', { name: 'Answer reveal' });
    await expect(reveal).toBeVisible();
    await reveal.getByText('HOW SCORE & SOURCE WORK', { exact: true }).click();
    await expect(reveal.getByRole('link', { name: /Unicode CLDR 49/ })).toHaveAttribute(
      'href',
      'https://raw.githubusercontent.com/unicode-org/cldr/96e54b273d2da4ec6fbad350ba19ff23fa24a588/common/supplemental/supplementalData.xml',
    );
    await page.getByRole('button', { name: i === 4 ? /see your atlas/i : /next round/i }).click();
  }
  await expect(page.getByRole('region', { name: 'Pilot complete' })).toBeVisible();
  await expect(page.locator('.pilot-total')).toContainText('0');
  await page.getByRole('link', { name: /open your personal atlas/i }).click();
  await expect(page.locator('.stage11-atlas-entry')).toHaveCount(1);
  await expect(page.locator('.stage11-atlas-entry .atlas-score')).toContainText('0');
});

test('Natural Earth polygons and small-country markers work in the compiled map', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('/#/daily');
  await expect(page.getByRole('note')).toContainText('Natural Earth 1:50m');
  await expect(page.locator('path.geo-country')).toHaveCount(248);

  const canada = page.locator('path.geo-country[data-code="CA"]');
  const path = await canada.getAttribute('d');
  expect(path?.match(/M/g)?.length).toBeGreaterThan(1);
  await expect(canada).toHaveAttribute('fill-rule', 'evenodd');

  const singapore = page.locator('path.geo-country[data-code="SG"]');
  await expect(singapore).toHaveAttribute('d', /^M.*Z$/);
  const marker = (code: string) => page.locator(`[data-marker-code="${code}"] circle`);
  const roster = (code: string) => page.locator(`button.geo-roster-item[data-code="${code}"]`);
  await marker('SG').click();
  await expect(roster('SG')).toHaveAttribute('aria-pressed', 'true');
  await page.getByRole('button', { name: 'MOVE', exact: true }).click();
  await marker('SG').click();
  await expect(roster('SG')).toHaveAttribute('aria-pressed', 'true');

  await page.getByRole('button', { name: /lock the map/i }).click();
  await expect(roster('SG')).toBeDisabled();
  await page.getByRole('button', { name: /next round/i }).click();
  await expect(page.getByText('ROUND 2 / 5')).toBeVisible();
  await marker('BH').click();
  await marker('QA').click();
  await expect(roster('BH')).toHaveAttribute('aria-pressed', 'true');
  await expect(roster('QA')).toHaveAttribute('aria-pressed', 'true');
});

test('overseas map units never claim the parent and disputes do not intercept clicks', async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 1000 });
  await page.goto('/#/daily');
  const map = page.locator('.geo-canvas');
  await expect(map.locator('.geo-disputed path')).toHaveCount(34);
  await expect(map.locator('.geo-disputed')).toHaveCSS('pointer-events', 'none');
  await expect(page.getByText('DISPUTED BOUNDARY', { exact: true })).toBeVisible();

  const data = await (await page.request.get('/data/geo/natural_earth_50m_pilot.json')).json();
  const feature = (id: string) => map.locator(`[data-feature-id="${id}"]`);
  for (const id of ['GLP', 'GUF', 'MTQ', 'MYT', 'REU', 'TKL', 'HKG', 'MAC', 'PSX']) {
    await expect(feature(id)).toHaveClass(/geo-country--context/);
    await expect(feature(id)).toHaveAttribute('data-code', '');
  }

  await map.scrollIntoViewIfNeeded();
  for (const [outside, region, selectable] of [['GUF', 'FR', 'FXX'], ['TKL', 'NZ', 'NZL']]) {
    const roster = page.locator(`button.geo-roster-item[data-code="${region}"]`);
    const pointAt = async (id: string) => {
      const point = data.features.find((item: { id: string }) => item.id === id).point;
      return map.evaluate((svg: SVGSVGElement, [x, y]: [number, number]) => {
        const point = new DOMPoint(x, y).matrixTransform(svg.getScreenCTM()!);
        return { x: point.x, y: point.y };
      }, point);
    };
    const context = await pointAt(outside);
    await page.mouse.click(context.x, context.y);
    await expect(roster).toHaveAttribute('aria-pressed', 'false');
    const inside = await pointAt(selectable);
    await page.mouse.click(inside.x, inside.y);
    await expect(roster).toHaveAttribute('aria-pressed', 'true');
  }
});
