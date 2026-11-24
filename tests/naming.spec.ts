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
