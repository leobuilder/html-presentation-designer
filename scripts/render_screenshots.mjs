#!/usr/bin/env node
/** Render a static HTML deck into per-slide PNGs when Playwright is available. */
import { existsSync, mkdirSync } from "node:fs";
import { resolve } from "node:path";

const [input, output = "rendered-slides"] = process.argv.slice(2);
if (!input) {
  console.error("Usage: render_screenshots.mjs <deck.html> [output-directory]");
  process.exit(2);
}

let chromium;
try {
  ({ chromium } = await import("playwright"));
} catch {
  console.error("Playwright is required for rendering. Install it in the execution environment, then rerun this command.");
  process.exit(3);
}

const file = resolve(input);
if (!existsSync(file)) {
  console.error(`Deck not found: ${file}`);
  process.exit(2);
}
const out = resolve(output);
mkdirSync(out, { recursive: true });
const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
await page.goto(`file://${file}`, { waitUntil: "networkidle" });
const slides = await page.locator("[data-presentation-deck] > [data-slide]").count();
if (!slides) {
  await page.screenshot({ path: `${out}/slide-01.png`, fullPage: true });
} else {
  for (let i = 0; i < slides; i += 1) {
    await page.evaluate((index) => {
      for (const [i, slide] of [...document.querySelectorAll("[data-presentation-deck] > [data-slide]")].entries()) slide.hidden = i !== index;
    }, i);
    await page.screenshot({ path: `${out}/slide-${String(i + 1).padStart(2, "0")}.png` });
  }
}
await browser.close();
console.log(`Rendered ${slides || 1} screenshot(s) to ${out}`);
