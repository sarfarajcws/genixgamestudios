// Verifies that every internal link and asset in dist/ points at a real file.
import { readdirSync, readFileSync, existsSync, statSync } from 'node:fs';
import path from 'node:path';

const walk = (d) => readdirSync(d, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(path.join(d, e.name)) : path.join(d, e.name)));
const pages = walk('dist').filter((f) => f.endsWith('.html'));
const broken = [];
let checked = 0;

for (const page of pages) {
  const html = readFileSync(page, 'utf8');
  for (const [, url] of html.matchAll(/(?:href|src|srcset)="(\/[^"#?\s]*)/g)) {
    let file = path.join('dist', url);
    if (existsSync(file) && statSync(file).isDirectory()) file = path.join(file, 'index.html');
    checked += 1;
    if (!existsSync(file)) broken.push(`${page}: ${url}`);
  }
}
console.log(`${pages.length} pages, ${checked} internal references checked, ${broken.length} broken.`);
if (broken.length) { console.log(broken.join('\n')); process.exit(1); }
