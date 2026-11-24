import { chromium, webkit, devices } from 'playwright';

const [axePath, browserName = 'chromium'] = process.argv.slice(2);
if (!axePath || !['chromium', 'webkit'].includes(browserName)) {
  throw new Error('Usage: node tools/qa_accessibility_probe.mjs /path/to/axe.min.js [chromium|webkit]');
}
const base = 'http://127.0.0.1:5186';
(async () => {
  const engine = browserName === 'webkit' ? webkit : chromium;
  const browser = await engine.launch();
  console.log('Browser', engine.name(), browser.version());
  try {
    const context = await browser.newContext(engine === webkit ? devices['iPhone 13'] :
      {viewport: {width: 1280, height: 960}});
    const page = await context.newPage();
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await page.clock.setFixedTime(new Date(2026, 10, 24, 12));
    for (const view of ['home', 'daily', 'reveal', 'atlas', 'about']) {
      const start = Date.now();
      await page.goto(base + '/#/' + (view === 'reveal' ? 'daily' : view));
      if (view === 'daily' || view === 'reveal') {
        await page.locator('.geo-roster-item').first().waitFor();
        console.log(view, 'mount+ready ms', Date.now() - start);
      }
      if (view === 'reveal') {
        const first = page.locator('.geo-roster-item').first();
        if (engine === webkit) await first.tap(); else await first.click();
        await page.getByRole('button', { name: /lock the map/i }).click();
        await page.getByRole('region', {name: 'Answer reveal'}).waitFor();
        if (engine === webkit) {
          await page.reload();
          await page.getByRole('region', {name: 'Answer reveal'}).waitFor();
          console.log('WebKit iPhone 13 profile: tap, lock, reload recovery passed');
        }
      }
      await page.addScriptTag({path: axePath});
      const results = await page.evaluate(async () => {
        const report = await axe.run({runOnly: {type:'tag', values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});
        const rules = items => items.map(item => ({id: item.id, nodes: item.nodes.map(node => ({
          selector: node.target, summary: node.failureSummary,
        }))}));
        return { passes: report.passes.length, violations: rules(report.violations), incomplete: rules(report.incomplete) };
      });
      console.log(JSON.stringify({view,...results}));
    }
    if (errors.length) throw new Error(errors.join('\n'));
  } finally {
    await browser.close();
  }
})().catch(error => {console.error(error); process.exitCode = 1;});
