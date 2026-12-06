import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';

// The public address of the site, used for canonical URLs, Open Graph tags and the sitemap.
// Set SITE_URL in your host's settings. Vercel / Netlify addresses are picked up as a fallback.
const siteUrl =
  process.env.SITE_URL ||
  (process.env.VERCEL_PROJECT_PRODUCTION_URL && `https://${process.env.VERCEL_PROJECT_PRODUCTION_URL}`) ||
  process.env.URL || // Netlify
  'https://example.com';

export default defineConfig({
  site: siteUrl,
  output: 'static',
  trailingSlash: 'always',
  vite: { plugins: [tailwindcss()] },
});
