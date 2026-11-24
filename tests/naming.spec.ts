import {expect,test} from '@playwright/test';

test('worldwide Daily enforces preparation and expiry, counts unique countries and restores the deadline',async({page})=>{
  await page.clock.install({time:new Date(2026,10,24,12)});
  await page.clock.pauseAt(new Date(2026,10,24,12,0,1));
  await page.goto('/#/daily');
  await page.getByRole('button',{name:'Start round'}).click();
  const input=page.getByLabel('Country name',{exact:true});
  await expect(page.getByText('Get ready · 3')).toBeVisible();
  await page.clock.runFor(2900);
  await expect(input).toHaveCount(0);
  await page.clock.runFor(100);
  await expect(input).toBeFocused();
  for(const [guess,message] of [['Iceland','Iceland · +1'],['Iceland','Iceland already counted.'],['Canada','Canada does not match this rule.'],['Sri Lanka','Sri Lanka · +1']]){
    await input.fill(guess);await input.press('Enter');
    await expect(page.getByRole('status')).toHaveText(message);
  }
  await page.clock.runFor(20000);
  await page.reload();
  await expect(page.getByRole('timer')).toHaveText('10s');
  await page.clock.runFor(10000);
  await expect(input).toHaveCount(0);
  await expect(page.getByRole('heading',{name:/Time’s up · 2 of 40 named/})).toBeVisible();
  for(let i=1;i<5;i++){
    await page.getByRole('button',{name:'Next round'}).click();
    await page.getByRole('button',{name:'Start round'}).click();
    await page.clock.fastForward(33000);
  }
  await page.getByRole('link',{name:'Open your personal Atlas'}).click();
  await expect(page.getByRole('heading',{name:'2 countries named in five rounds'})).toBeVisible();
});
test('future timed practice opens directly and leaves Daily scores untouched',async({page})=>{
  await page.clock.install({time:new Date(2026,10,24,12)});
  await page.goto('/#/daily');
  await page.getByText('Play any level · 10 days / 50 puzzles').click();
  const links=page.locator('.practice-days a');
  await expect(links).toHaveCount(50);
  await links.last().click();
  await page.getByRole('button',{name:'Start round'}).click();
  await page.clock.fastForward(33000);
  await expect(page.getByRole('heading',{name:/Time’s up/})).toBeVisible();
  expect(await page.evaluate(()=>Object.keys(localStorage).filter(k=>k.startsWith('invisibleBorders.naming.')))).toEqual([]);
});

test('country taps and typed guesses share points and two browsers share the daily average',async({browser})=>{
  // Use a separate edition from the checkpoint tests, with no previous daily players.
  const first=await browser.newContext(),second=await browser.newContext();
  try {
    const pages=await Promise.all([first.newPage(),second.newPage()]);
    for(const page of pages){
      await page.clock.install({time:new Date(2026,10,27,12)});
      await page.clock.pauseAt(new Date(2026,10,27,12,0,1));
      await page.goto('http://127.0.0.1:5173/#/daily');
      await page.getByRole('button',{name:'Start round'}).click();
      await page.clock.runFor(3000);
      const map=page.getByLabel('World guessing map');
      await expect(map.locator('path[role=button]')).toHaveCount(197);
      // Click Brazil inside its mainland polygon (the representative point from the same map).
      const geo=await (await page.request.get('/data/geo/natural_earth_50m_pilot.json')).json();
      const position=geo.features.find((f:{id:string})=>f.id==='BRA').point;
      await map.scrollIntoViewIfNeeded();
      const pt=await map.evaluate((el:SVGSVGElement,[x,y])=>{
        const p=new DOMPoint(x,y).matrixTransform(el.getScreenCTM()!);return {x:p.x,y:p.y};
      },position);
      await page.mouse.click(pt.x,pt.y);
      await expect(page.getByRole('status')).toHaveText('Brazil · +1');
      const input=page.getByLabel('Country name',{exact:true});
      for(const country of ['Brazil','Canada','Mexico','Chile',...(page===pages[1]?['Peru','Cuba']:[])]){
        await input.fill(country);await input.press('Enter');
        if(country==='Brazil')await expect(page.getByRole('status')).toHaveText('Brazil already counted.');
      }
      const score=page===pages[0]?4:6;
      await expect(page.locator('.score-strip strong b')).toHaveText(String(score));
    }
    await expect(pages[1].locator('.score-strip span b')).toHaveText('5');
    await pages[0].clock.runFor(4100);
    await expect(pages[0].locator('.score-strip span b')).toHaveText('5');
    await pages[1].reload();
    await expect(pages[1].locator('.score-strip small')).toHaveText('2 daily players on this server');
    await expect(pages[1].locator('.score-strip span b')).toHaveText('5');
  }finally{await first.close();await second.close();}
});
