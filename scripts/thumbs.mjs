// Render the small figures of the Research list to public/papers/thumbs/<slug>.jpg.
// Run after adding or changing a figure in public/research-figures.js:
//   python3 scripts/build.py && npx vite --port 5173 &
//   node scripts/thumbs.mjs http://localhost:5173     (needs Playwright with Chromium)
//   python3 scripts/build.py
import { mkdirSync } from 'node:fs'
import { createRequire } from 'node:module'
const { chromium } = createRequire(import.meta.url)('playwright')
const out = new URL('../public/papers/thumbs/', import.meta.url).pathname
mkdirSync(out, { recursive: true })
const browser = await chromium.launch()
const page = await browser.newPage({ viewport: { width: 1000, height: 800 } })
await page.goto((process.argv[2] || 'http://localhost:5173') + '/research/')
await page.waitForTimeout(3000)
// Only the drawing: no frame, no label, cropped to the centre, at 108 px for a 36 px slot.
await page.addStyleTag({ content: '.ftag{display:none}.shot{position:fixed!important;inset:0 auto auto 0;width:108px!important;height:108px!important;z-index:99;margin:0!important;border:0!important;outline:0!important}' })
for (const id of await page.$$eval('details.pl', (ds) => ds.map((d) => d.id))) {
  await page.evaluate((id) => {
    document.querySelector('.shot')?.remove()
    const plate = document.querySelector(`#ill-${id}`)?.closest('.fplate')
    if (!plate) return
    const c = plate.cloneNode(true)
    c.classList.add('shot')
    c.querySelector('svg').setAttribute('viewBox', '-.9 -.9 1.8 1.8')
    c.querySelectorAll('line,path,polyline,polygon,circle').forEach((e) => {
      const w = parseFloat(e.getAttribute('stroke-width'))
      if (w) e.setAttribute('stroke-width', w * 1.5)
    })
    document.body.append(c)
  }, id)
  if (await page.$('.shot')) await page.screenshot({ path: `${out}${id}.jpg`, type: 'jpeg', quality: 85, clip: { x: 0, y: 0, width: 108, height: 108 } })
}
await browser.close()
