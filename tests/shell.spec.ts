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
