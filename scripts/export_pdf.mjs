#!/usr/bin/env node
/** Export a static deck to PDF when Playwright is available. */
import { existsSync } from "node:fs";
import { resolve } from "node:path";

const [input, output = "presentation.pdf"] = process.argv.slice(2);
if (!input) {
  console.error("Usage: export_pdf.mjs <deck.html> [output.pdf]");
  process.exit(2);
}
let chromium;
try {
  ({ chromium } = await import("playwright"));
} catch {
  console.error("Playwright is required for PDF export. Install it in the execution environment, then rerun this command.");
  process.exit(3);
}
const file = resolve(input);
if (!existsSync(file)) {
  console.error(`Deck not found: ${file}`);
  process.exit(2);
}
const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
await page.goto(`file://${file}`, { waitUntil: "networkidle" });
await page.pdf({ path: resolve(output), width: "13.333in", height: "7.5in", printBackground: true, preferCSSPageSize: false });
await browser.close();
console.log(`Wrote ${resolve(output)}`);
