/** Single access point for game data. Every page reads games through this file. */
import { existsSync } from 'node:fs';
import path from 'node:path';
import raw from '../data/games.json';
import site from '../data/site.json';

export const RELEASE_STATUSES = {
  released: 'Released',
  'early-access': 'Early access',
  'coming-soon': 'Coming soon',
};

/** Returns a usable https link, or '' for empty / placeholder / unsafe values. */
export function safeUrl(url) {
  if (typeof url !== 'string' || !url.trim()) return '';
  try {
    const u = new URL(url);
    const placeholder = /(^|\.)example\.(com|org|net)$/i.test(u.hostname);
    return u.protocol === 'https:' && !placeholder ? u.href : '';
  } catch {
    return '';
  }
}

/** Local images that don't exist are swapped for the fallback at build time. */
export function image(src) {
  if (/^https:\/\//.test(src || '')) return src;
  if (src && existsSync(path.join(process.cwd(), 'public', src))) return src;
  if (src) console.warn(`[images] Missing file: public${src} (using fallback)`);
  return site.images.fallback;
}

export const formatDate = (iso) =>
  iso
    ? new Intl.DateTimeFormat('en-GB', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' }).format(new Date(iso))
    : 'To be announced';

/** Fails the build with a readable message when games.json has a mistake. */
function validate(games) {
  const errors = [];
  const slugs = new Set();
  const ids = new Set();
  games.forEach((g, i) => {
    const name = g.title || `entry #${i + 1}`;
    for (const key of ['id', 'title', 'slug', 'shortDescription', 'description', 'genre', 'platform', 'status']) {
      if (!g[key]) errors.push(`${name}: "${key}" is required`);
    }
    if (g.slug && !/^[a-z0-9]+(-[a-z0-9]+)*$/.test(g.slug)) errors.push(`${name}: slug may only use a-z, 0-9 and hyphens`);
    if (slugs.has(g.slug)) errors.push(`${name}: duplicate slug "${g.slug}"`);
    if (ids.has(g.id)) errors.push(`${name}: duplicate id "${g.id}"`);
    slugs.add(g.slug);
    ids.add(g.id);
    if (!['published', 'draft'].includes(g.status)) errors.push(`${name}: status must be "published" or "draft"`);
    if (g.releaseStatus && !RELEASE_STATUSES[g.releaseStatus]) errors.push(`${name}: unknown releaseStatus "${g.releaseStatus}"`);
    const current = (g.versions || []).find((v) => v.version === g.latestVersion);
    if (g.latestVersion && (g.versions || []).length && !current) {
      errors.push(`${name}: latestVersion "${g.latestVersion}" is not listed in "versions"`);
    }
    if (current?.downloadUrl && g.downloadUrl && current.downloadUrl !== g.downloadUrl) {
      errors.push(`${name}: "downloadUrl" differs from the downloadUrl of version ${current.version}`);
    }
  });
  if (errors.length) throw new Error(`Problems in src/data/games.json:\n- ${errors.join('\n- ')}`);
}

validate(raw);

function normalise(g) {
  const versions = [...(g.versions || [])].sort((a, b) => (b.releaseDate || '').localeCompare(a.releaseDate || ''));
  const current = versions.find((v) => v.version === g.latestVersion);
  const comingSoon = g.releaseStatus === 'coming-soon';
  return {
    ...g,
    releaseStatus: g.releaseStatus || 'released',
    cover: image(g.cover),
    screenshots: (g.screenshots || []).map(image),
    downloadUrl: comingSoon ? '' : safeUrl(g.downloadUrl || current?.downloadUrl),
    fileSize: g.fileSize || current?.fileSize || '',
    versions: versions.map((v) => ({ ...v, downloadUrl: safeUrl(v.downloadUrl) })),
    url: `/games/${g.slug}/`,
  };
}

/** Published games only, newest first. Drafts never leave this file. */
export const games = raw
  .filter((g) => g.status === 'published')
  .map(normalise)
  .sort((a, b) => (b.releaseDate || '').localeCompare(a.releaseDate || ''));

export const featuredGame = games.find((g) => g.featured) || games[0];

export const latestGames = (limit = 4) =>
  games.filter((g) => g.slug !== featuredGame?.slug && g.releaseStatus !== 'coming-soon').slice(0, limit);

export const relatedGames = (game, limit = 3) =>
  games
    .filter((g) => g.slug !== game.slug)
    .sort((a, b) => Number(b.genre === game.genre) - Number(a.genre === game.genre))
    .slice(0, limit);

export const hasSamples = games.some((g) => g.isSample);
