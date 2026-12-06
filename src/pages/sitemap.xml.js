import { games } from '../utils/games.js';

export function GET({ site }) {
  // Sample games are marked noindex, so they are left out here too.
  const paths = ['/', '/games/', '/about/', '/contact/', ...games.filter((g) => !g.isSample).map((g) => g.url)];
  const urls = paths.map((p) => `  <url><loc>${new URL(p, site).href}</loc></url>`).join('\n');
  return new Response(
    `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls}\n</urlset>\n`,
    { headers: { 'Content-Type': 'application/xml' } },
  );
}
