import { test, expect } from '@playwright/test';

// Release-readiness smoke tests exercise the compiled Vite preview.
// They intentionally assert that this remains a pilot, not a published Daily.
test.beforeEach(async ({ page }) => {
  await page.clock.setFixedTime(new Date(2026, 10, 24, 12));
  await page.goto('/');
  await page.evaluate(() => localStorage.clear());
});

test('opening screen routes to the real five-round pilot, with release disclaimer', async ({ page }) => {
  await expect(page.getByRole('heading', { name: /world is divided/i })).toBeVisible();
  await page.getByRole('link', { name: /open the atlas/i }).click();
  await page.getByRole('link',{name:'Play the map edition'}).click();
  await expect(page.getByRole('heading', { name: /daily expedition/i })).toBeVisible();
  await page.getByText('Map and sources', {exact:true}).click();
  await expect(page.getByText(/five-round pre-release pilot/i)).toBeVisible();
  await expect(page.getByRole('button',{name:/country list/i})).toHaveCount(0);
  await expect(page.locator('path.geo-country[role=button]')).toHaveCount(32);
});

test('claiming, locking, navigating, and recovering from reload', async ({ page }) => {
  await page.goto('/?map=1#/daily');
  const first = page.locator('path.geo-country[role=button]').first();
  await expect(first).toBeVisible();
  await first.focus();
  await first.press('Enter');
  await expect(first).toHaveAttribute('aria-pressed', 'true');
  await page.reload();
  await expect(page.locator('path.geo-country[role=button]').first()).toHaveAttribute('aria-pressed', 'true');
  await page.getByRole('button', { name: /lock the map/i }).click();
  await expect(page.getByRole('region', { name: 'Answer reveal' })).toBeVisible();
  await expect(page.locator('path.geo-country[role=button]').first()).toBeDisabled();
  await page.reload();
  await expect(page.getByRole('region', { name: 'Answer reveal' })).toBeVisible();
  await page.getByRole('button', { name: /next round/i }).click();
  await expect(page.getByText('ROUND 2 / 5')).toBeVisible();
});

test('five skipped rounds produce a saved atlas; practice cannot overwrite it', async ({ page }) => {
  await page.goto('/?map=1#/daily');
  for (let i = 0; i < 5; i++) {
    await page.getByRole('button', { name: /skip \/ reveal without claims/i }).click();
    const reveal = page.getByRole('region', { name: 'Answer reveal' });
    await expect(reveal).toBeVisible();
    await reveal.getByText('HOW SCORE & SOURCE WORK', { exact: true }).click();
    const expectedSource = i === 4 ? /raw.githubusercontent.com\/unicode-org\/cldr/ : /github.com\/mledoze\/countries\/blob/;
    await expect(reveal.getByRole('link')).toHaveAttribute('href', expectedSource);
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
  await page.goto('/?map=1#/daily');
  await page.getByText('Map and sources',{exact:true}).click();
  await expect(page.getByRole('note')).toContainText('Natural Earth 1:50m');
  await expect(page.locator('path.geo-country')).toHaveCount(248);

  const canada = page.locator('path.geo-country[data-code="CA"]');
  const path = await canada.getAttribute('d');
  expect(path?.match(/M/g)?.length).toBeGreaterThan(1);
  await expect(canada).toHaveAttribute('fill-rule', 'evenodd');

  const singapore = page.locator('path.geo-country[data-code="SG"]');
  await expect(singapore).toHaveAttribute('d', /^M.*Z$/);
  const marker = (code: string) => page.locator(`[data-marker-code="${code}"] circle`);
  const roster = (code: string) => page.locator(`path.geo-country[role=button][data-code="${code}"]`);
  await marker('SG').click();
  await expect(roster('SG')).toHaveAttribute('aria-pressed', 'true');
  const pin = await marker('SG').boundingBox();
  const x = pin!.x + pin!.width/2, y = pin!.y + pin!.height/2;
  await page.mouse.move(x,y);
  await page.mouse.down();
  await page.mouse.move(x+20,y+10,{steps:4});
  await page.mouse.move(x,y,{steps:4});
  await page.mouse.up();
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
  await page.goto('/?map=1#/daily');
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
    const roster = page.locator(`path.geo-country[role=button][data-code="${region}"]`);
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

test('local dates rotate the preview, preserve progress, and let past editions play unsaved', async ({ page }) => {
  await page.goto('/?map=1#/daily');
  await expect(page.getByRole('heading', { name: /no listed land neighbours/i })).toBeVisible();

  await page.clock.setFixedTime(new Date(2026, 10, 25, 0, 1));
  await page.evaluate(() => window.dispatchEvent(new Event('focus')));
  await expect(page.getByRole('heading', { name: /are landlocked/ })).toBeVisible();
  await expect(page.locator('path.geo-country[role=button]')).toHaveCount(32);
  await page.locator('path.geo-country[data-code="US"]').press('Enter');
  await page.reload();
  await expect(page.locator('path.geo-country[role=button][data-code="US"]')).toHaveAttribute('aria-pressed', 'true');

  async function skipFive() {
    for (let step = 0; step < 5; step++) {
      await page.getByRole('button', { name: /skip \/ reveal without claims/i }).click();
      await page.getByRole('button', { name: step === 4 ? /see your atlas/i : /next round/i }).click();
    }
  }
  await skipFive();
  await page.getByRole('link', { name: /open your personal atlas/i }).click();
  await expect(page.locator('.stage11-atlas-entry')).toContainText('2026-11-25');

  await page.clock.setFixedTime(new Date(2026, 10, 26, 12));
  await page.goto('/?map=1#/daily');
  await expect(page.getByRole('heading', { name: /list Portuguese/ })).toBeVisible();
  await expect(page.locator('path.geo-country[role=button][data-code="US"]')).toHaveAttribute('aria-pressed', 'false');

  await page.clock.setFixedTime(new Date(2026, 11, 4, 12));
  await page.evaluate(() => window.dispatchEvent(new Event('focus')));
  await expect(page.getByRole('heading', { name: 'NO EDITION FOR THIS DATE' })).toBeVisible();
  await page.getByText('Play any level · 10 days / 50 puzzles', { exact: true }).click();
  await page.getByRole('link', { name: '2026-11-24', exact: true }).click();
  await expect(page.getByText(/PRACTICE · 2026-11-24 · NO SAVING/)).toBeVisible();
  await expect(page.getByRole('heading', { name: /no listed land neighbours/i })).toBeVisible();
  await skipFive();
  await page.getByRole('link', { name: /open your personal atlas/i }).click();
  await expect(page.locator('.stage11-atlas-entry')).toHaveCount(1);
  await expect(page.locator('.stage11-atlas-entry')).toContainText('2026-11-25');
});

test('one hint narrows one round without exposing answers or resetting on reload', async ({ page }) => {
  await page.goto('/?map=1#/daily');
  const dimmed = page.locator('path.hint-excluded');
  await expect(dimmed).toHaveCount(0);
  await page.getByRole('button', { name: /1 daily hint/ }).click();
  expect(await dimmed.count()).toBeGreaterThan(0);
  await page.reload();
  await expect(page.getByRole('button', { name: /hint active/i })).toBeDisabled();
  await page.getByRole('button', { name: /skip \/ reveal/i }).click();
  await page.getByRole('button', { name: /next round/i }).click();
  await expect(page.getByRole('button', { name: /Daily hint used/i })).toBeDisabled();
  await expect(dimmed).toHaveCount(0);
  await page.clock.setFixedTime(new Date(2026, 10, 25, 12));
  await page.evaluate(() => window.dispatchEvent(new Event('focus')));
  await expect(page.getByRole('button', { name: /1 daily hint/ })).toBeEnabled();
});

test('mobile cover keeps the title, artwork, copy and play button inside the screen', async ({ page }) => {
  for (const width of [320, 347, 375, 390, 430]) {
    await page.setViewportSize({ width, height: 800 });
    await page.goto('/');
    for (const selector of ['.main-nav a:last-child','.hero-topline span:last-child','.hero-word--first','.hero-word--second','.hero-art-window','.hero-copy','.play-button']) {
      const box = await page.locator(selector).boundingBox();
      expect(box!.x, selector).toBeGreaterThanOrEqual(0);
      expect(box!.x + box!.width, selector).toBeLessThanOrEqual(width);
    }
  }
});

test('all fifty levels open directly for practice, including future dates', async ({ page })=>{
  await page.goto('/?map=1#/daily');
  await page.getByText('Play any level · 10 days / 50 puzzles').click();
  const links=page.locator('.practice-days a[href*="round="]');
  await expect(links).toHaveCount(50);
  const options=await links.evaluateAll(nodes=>nodes.map(node=>({href:node.getAttribute('href')!,prompt:node.textContent!})));
  for(const option of options){
    await page.goto('/'+option.href);
    await expect(page.locator('.geo-instrument h2')).toHaveText(option.prompt);
  }
  await page.getByRole('button',{name:/skip \/ reveal/i}).click();
  await page.getByRole('link',{name:/next practice puzzle/i}).click();
  await expect(page.locator('.geo-instrument h2')).toHaveText(options[0].prompt);
  expect(await page.evaluate(()=>Object.keys(localStorage).filter(key=>key.includes('.progress.') && !key.includes('2026-11-24')))).toEqual([]);
});

test('every country has the same neutral fill before and after a claim and reveal', async ({ page })=>{
  await page.goto('/?map=1#/daily');
  const land=page.locator('.geo-country');
  const assertNeutral=async()=>expect(await land.evaluateAll(paths=>[...new Set(paths.map(p=>getComputedStyle(p).fill))])).toEqual(['rgb(238, 238, 238)']);
  await expect(land).toHaveCount(248);
  await assertNeutral();
  await page.getByRole('button',{name:'Canada',exact:true}).press('Enter');
  await assertNeutral();
  await page.getByRole('button',{name:/lock the map/i}).click();
  await assertNeutral();
});

test('cover fits a narrow preview embedded in a wider browser', async ({ page })=>{
  await page.setViewportSize({width:1024,height:900});
  await page.goto('/');
  for(const width of [280,320,347,356,390]){
    await page.locator('#root').evaluate((node,w)=>{node.style.width=w+'px';},width);
    const clipped=await page.locator('.main-nav a,.hero-word,.hero-copy,.hero-art-window,.play-button').evaluateAll((nodes,w)=>nodes.filter(node=>{
      const box=node.getBoundingClientRect();
      return box.left<0 || box.right>w;
    }).map(node=>node.className),width);
    expect(clipped).toEqual([]);
  }
});

test('one-finger drag pans a zoomed map without claiming the country underneath', async ({page,context})=>{
  await page.goto('/?map=1#/daily');
  await page.getByRole('button',{name:'Zoom in'}).click();
  const map=page.locator('.geo-canvas');
  await map.scrollIntoViewIfNeeded();
  const before=await map.getAttribute('viewBox');
  const findCountryPoint=()=>map.evaluate(svg=>{
    const rect=svg.getBoundingClientRect();
    for(let y=rect.top+10;y<rect.bottom-20;y+=5){
      for(let x=rect.left+10;x<rect.right-40;x+=5){
        const target=document.elementFromPoint(x,y);
        const interior = [[-6,0],[6,0],[0,-6],[0,6]].every(([dx,dy])=>
          document.elementFromPoint(x+dx,y+dy)===target);
        if(interior && target?.matches('.geo-country--eligible'))return {x,y,code:target.getAttribute('data-code')};
      }
    }
    throw Error('No playable country in viewport');
  });
  let point=await findCountryPoint();
  const session=await context.newCDPSession(page);
  const touch=(type:'touchStart'|'touchMove'|'touchEnd',offset=0)=>session.send('Input.dispatchTouchEvent',{
    type,touchPoints:type==='touchEnd'?[]:[{x:point.x+offset,y:point.y}],
  });
  await touch('touchStart');
  await touch('touchEnd');
  const country=map.locator(`path[data-code="${point.code}"]`);
  await expect(country).toHaveAttribute('aria-pressed','true');
  await touch('touchStart');
  await touch('touchMove',32);
  await touch('touchEnd');
  await expect(map).not.toHaveAttribute('viewBox',before!);
  await expect(map.locator('[aria-pressed=true]')).toHaveCount(1);
  await expect(country).toHaveAttribute('aria-pressed','true');
  point=await findCountryPoint();
  const nextCountry=map.locator(`path[data-code="${point.code}"]`);
  const wasClaimed=await nextCountry.getAttribute('aria-pressed');
  await touch('touchStart');
  await touch('touchEnd');
  await expect(nextCountry).toHaveAttribute('aria-pressed',wasClaimed==='true'?'false':'true');
});
