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
    await expect(page.getByRole('region', { name: 'Answer reveal' })).toBeVisible();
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
  await expect(page.locator('path.geo-country')).toHaveCount(242);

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
