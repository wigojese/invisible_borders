import { devices, expect, test } from '@playwright/test';

const day = new Date(2026, 10, 24, 12);

test('keyboard claim, reveal, inspect and advance keep focus in the round', async ({ page }) => {
  await page.clock.setFixedTime(day);
  await page.goto('/#/daily');
  await page.getByRole('link', { name: 'Skip to content' }).focus();
  await page.keyboard.press('Enter');
  await expect(page.getByRole('main')).toBeFocused();
  await expect(page).toHaveURL(/#\/daily$/);
  const toggle = page.getByRole('button', { name: /country list/i });
  const roster = page.getByRole('group', { name: 'Eligible territory list' });
  const first = roster.getByRole('button').first();
  await toggle.focus();
  await expect(roster).toHaveCount(0);
  await page.keyboard.press('Enter');
  await page.keyboard.press('Tab');
  await expect(first).toBeFocused();
  await page.keyboard.press('Space');
  await expect(first).toHaveAttribute('aria-pressed', 'true');
  const lock = page.getByRole('button', { name: /lock the map/i });
  await toggle.focus();
  await page.keyboard.press('Enter');
  await expect(roster).toHaveCount(0);
  await lock.focus();
  await page.keyboard.press('Enter');
  const reveal = page.getByRole('region', { name: 'Answer reveal' });
  await expect(reveal).toBeFocused();
  await page.keyboard.press('Tab');
  await expect(page.getByRole('button', { name: 'Inspect places' })).toBeFocused();
  await page.keyboard.press('Enter');
  await expect(roster).toBeFocused();
  await expect(first).toBeDisabled();
  const next = page.getByRole('button', { name: /next round/i });
  await next.focus();
  await page.keyboard.press('Enter');
  await expect(page.locator('.geo-instrument h2')).toBeFocused();
  await expect(page.getByText('ROUND 2 / 5')).toBeVisible();
});

test('320 and 640 CSS-pixel reflow preserves controls with forced colors and reduced motion', async ({ page }) => {
  await page.clock.setFixedTime(day);
  await page.emulateMedia({ reducedMotion: 'reduce', forcedColors: 'active' });
  for (const width of [640, 320]) {
    await page.setViewportSize({ width, height: 800 });
    await page.goto('/#/daily');
    await page.getByRole('button',{name:/country list/i}).click();
    const first = page.locator('.geo-roster-item').first();
    await expect(first).toBeVisible();
    await expect(page.locator('.geo-country').first()).toHaveCSS('transition-duration', '0s');
    await first.focus();
    await page.keyboard.press('Space');
    await expect(first).toHaveAttribute('aria-pressed', 'true');
    expect(await first.evaluate(node => {
      const style = getComputedStyle(node);
      return style.outlineStyle !== 'none' && parseFloat(style.outlineWidth) >= 2;
    })).toBe(true);
    const widths = await page.evaluate(() => ({
      viewport: document.documentElement.clientWidth,
      document: document.documentElement.scrollWidth,
      map: document.querySelector('.geo-instrument')!.getBoundingClientRect().right,
      roster: document.querySelector('.geo-roster-panel')!.getBoundingClientRect().right,
    }));
    expect(widths.document).toBeLessThanOrEqual(widths.viewport);
    expect(widths.map).toBeLessThanOrEqual(widths.viewport);
    expect(widths.roster).toBeLessThanOrEqual(widths.viewport);
    await page.getByRole('button', { name: /lock the map/i }).click();
    await expect(page.getByRole('region', { name: 'Answer reveal' })).toBeVisible();
    await page.getByRole('button', { name: /next round/i }).click();
  }
});

test('emulated mobile touch can claim a small country via its roster and zoom the map', async ({ browser }) => {
  for (const device of [devices['Pixel 7'], devices['iPhone 13']]) {
    const context = await browser.newContext({
      viewport: device.viewport, deviceScaleFactor: device.deviceScaleFactor,
      isMobile: true, hasTouch: true, userAgent: device.userAgent,
    });
    try {
      const page = await context.newPage();
      await page.clock.setFixedTime(day);
      await page.goto('http://127.0.0.1:5173/#/daily');
      await page.getByRole('button',{name:/country list/i}).tap();
      const singapore = page.getByRole('button', { name: /Singapore/ });
      await expect(singapore).toBeVisible();
      expect((await singapore.boundingBox())!.height).toBeGreaterThanOrEqual(44);
      await singapore.tap();
      await expect(singapore).toHaveAttribute('aria-pressed', 'true');
      const map = page.locator('.geo-canvas');
      await page.getByRole('button', { name: 'Zoom in' }).tap();
      await expect(map).not.toHaveAttribute('viewBox', '0 0 900 452');
      await page.getByRole('button', { name: 'Reset map' }).tap();
      await expect(map).toHaveAttribute('viewBox', '0 0 900 452');
    } finally {
      await context.close();
    }
  }
});

test('denied local storage still allows a round and reports the saving failure', async ({ page }) => {
  await page.clock.setFixedTime(day);
  await page.addInitScript(() => Object.defineProperty(window, 'localStorage', {
    get() { throw new DOMException('Denied for test', 'SecurityError'); },
  }));
  await page.goto('/#/daily');
  await expect(page.getByText(/local saving is unavailable/i)).toBeVisible();
  await page.getByRole('button', { name: /skip \/ reveal without claims/i }).click();
  await expect(page.getByRole('region', { name: 'Answer reveal' })).toBeVisible();
  await page.reload();
  await expect(page.getByRole('button', { name: /skip \/ reveal without claims/i })).toBeVisible();
});

test('an Atlas-only quota error is reported after finishing the five rounds', async ({ page }) => {
  await page.clock.setFixedTime(day);
  await page.addInitScript(() => {
    const original = Storage.prototype.setItem;
    Storage.prototype.setItem = function (key, value) {
      if (key === 'invisibleBorders.stage11.atlas.v1') throw new DOMException('Full for test', 'QuotaExceededError');
      original.call(this, key, value);
    };
  });
  await page.goto('/#/daily');
  for (let i = 0; i < 5; i++) {
    await page.getByRole('button', { name: /skip \/ reveal without claims/i }).click();
    await page.getByRole('button', { name: i === 4 ? /see your atlas/i : /next round/i }).click();
  }
  await expect(page.getByRole('region', { name: 'Pilot complete' })).toBeVisible();
  await expect(page.getByText(/local saving is unavailable/i)).toBeVisible();
});
