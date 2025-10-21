import { chromium } from 'playwright'
import fs from 'node:fs/promises'
import path from 'node:path'
import { computeMetrics } from './metrics.ts'

const HTML_SHELL = await fs.readFile('./eval/examples/index.html', 'utf-8')

export async function runOne({ code, id = 'sample' }) {
  const dir = `out/eval/${id}` 
  await fs.mkdir(dir, { recursive: true })
  const html = HTML_SHELL.replace('/*__USER_CODE__*/', code)
  const htmlPath = path.join(dir, 'index.html')
  await fs.writeFile(htmlPath, html, 'utf-8')
  const browser = await chromium.launch({ headless: true })
  const page = await browser.newPage()
  await page.goto('file://' + htmlPath)
  await page.waitForTimeout(3000)
  const perf = await page.evaluate(() => window.__ANIME_METRICS__)
  await browser.close()
  const metrics = computeMetrics(perf)
  await fs.writeFile(path.join(dir, 'metrics.json'), JSON.stringify(metrics, null, 2))
  return metrics
}
