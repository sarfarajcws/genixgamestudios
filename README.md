# GENIX GAME STUDIOS — website

A fully static website built with Astro 7, Tailwind CSS 4 and a little vanilla JavaScript. No backend, database or paid service.

## Requirements and commands

Node.js 24 LTS recommended (see `.nvmrc`; Astro 7 needs a recent Node 22 or newer).

```bash
npm install          # install dependencies
npm run dev          # development server at http://localhost:4321
npm run build        # production build into dist/
npm run preview      # preview the production build
npm run check:links  # after a build: check internal links and assets
```

## Before you go live

- [ ] Replace the sample games in `src/data/games.json` with your real ones.
- [ ] Set your real `email` and social `url`s in `src/data/site.json`.
- [ ] Replace the placeholder artwork.
- [ ] Review the About page wording (`src/pages/about.astro`); the vision, mission and process text is drafted for you.
- [ ] Set `SITE_URL` on your host (see Deployment).

## Project structure

```
public/images/{brand,games,screenshots,banners,placeholders}/   images
public/favicon/ + public/favicon.ico                            icons
src/data/games.json     all game content
src/data/site.json      name, tagline, email, socials, logo and banner paths
src/components/  src/layouts/  src/pages/  src/scripts/  src/styles/  src/utils/
brand-source/logo.png   your original logo
scripts-dev/            optional helper scripts
```

## Add a new game

1. Pick a slug, e.g. `star-garden` (lowercase letters, numbers, hyphens).
2. Add `public/images/games/star-garden/cover.webp` (16:9, e.g. 960×540).
3. Add screenshots in `public/images/screenshots/star-garden/` (16:9, e.g. 1280×720).
4. Add an object to the array in `src/data/games.json`:

```json
{
  "id": "game-007",
  "title": "Star Garden",
  "slug": "star-garden",
  "shortDescription": "One sentence for cards.",
  "description": "Full description for the game page.",
  "genre": "Puzzle",
  "mode": "Single Player",
  "platform": "Android",
  "status": "published",
  "releaseStatus": "released",
  "featured": false,
  "cover": "/images/games/star-garden/cover.webp",
  "screenshots": ["/images/screenshots/star-garden/screenshot-1.webp"],
  "trailerUrl": "",
  "releaseDate": "2027-01-15",
  "latestVersion": "1.0.0",
  "fileSize": "50 MB",
  "minimumAndroidVersion": "Android 10",
  "downloadUrl": "",
  "versions": [
    { "version": "1.0.0", "releaseDate": "2027-01-15", "fileSize": "50 MB", "downloadUrl": "", "changelog": ["Initial release."] }
  ]
}
```

The card, game page, genre filter and related games are generated from this.

| Field | Meaning |
|---|---|
| `status` | `published` is public; `draft` is hidden everywhere |
| `releaseStatus` | `released`, `early-access` or `coming-soon` (no download) |
| `featured` | `true` puts the game in the homepage feature (first match, newest first) |
| `releaseDate` | `YYYY-MM-DD`; sets the order of Latest Releases |
| `mode` | optional extra tag on the featured card |
| `trailerUrl` | optional https YouTube link or `.mp4`/`.webm` file |
| `isSample` | marks placeholder entries: shows "Sample", and the page is `noindex` and left out of the sitemap. **Do not** set it on real games |

The build stops with a readable message for duplicate slugs or ids, missing required fields, or a `latestVersion` that isn't in `versions`. A missing image shows the fallback and prints a warning.

Note: `public/` is copied as-is, so don't put unreleased art there while a game is a draft if it must stay secret.

## Update a game

Edit its object in `games.json`, then rebuild (or push, if your host builds from Git). To remove it from the site, set `"status": "draft"`.

## Publish a new APK version

APK files live in **GitHub Releases**, never in this repository.

1. On GitHub, open a **public** repository (it can be separate, e.g. `genix-downloads`) → Releases → Draft a new release.
2. Create a tag such as `star-garden-v1.1.0`, attach the `.apk`, and publish.
3. Right-click the attached file and copy its link:
   `https://github.com/<you>/<repo>/releases/download/<tag>/<file>.apk`
4. In `games.json`:
   - add a new entry to `versions` with the version, date, size, link and changelog;
   - set `latestVersion`, `fileSize` and `downloadUrl` to match it.
5. Rebuild and deploy.

An empty link, a non-https link or an `example.com` link is treated as "not available": the page shows **APK coming soon** and no link is created.

## Replace logos and images

Easiest: overwrite a file, keeping its name. To use different names, change the paths in `src/data/site.json`.

| Asset | File in `public/` |
|---|---|
| Desktop header logo | `images/brand/logo-header-desktop-{dark,light}.png` |
| Mobile header logo | `images/brand/logo-header-mobile-{dark,light}.png` |
| Footer logo | `images/brand/logo-footer-{dark,light}.png` |
| G mark (About) | `images/brand/mark.png` |
| Favicons | `favicon.ico`, `favicon/*.png` |
| Hero art (about 2.5:1, subject left of centre) | `images/banners/hero.webp` |
| "Explore" banner (2:1) | `images/banners/explore.webp` |
| Social share image (1200×630) | `images/banners/og-default.png` |
| Fallback image | `images/placeholders/fallback.webp` |

`dark` means "used on the dark theme". If your new logo has different proportions, update `width`/`height` in `site.json`.

To rebuild all logo variants and favicons from `brand-source/logo.png` (needs Python and Pillow):
`python3 scripts-dev/make-brand.py brand-source/logo.png`. The crop positions in that script fit the current logo only.

`scripts-dev/make-placeholders.py` draws the temporary artwork. **Running it again overwrites your files** in those paths.

## Deployment (free subdomain)

Push the project to a GitHub repository first.

**Vercel**
1. Sign in at vercel.com with GitHub → Add New → Project → import the repository.
2. The Astro preset is detected (build `npm run build`, output `dist`).
3. Deploy. You get `https://<project>.vercel.app`.
4. Settings → Environment Variables: add `SITE_URL` with that address, then redeploy.

**Netlify**
1. Sign in at netlify.com → Add new project → Import from Git → pick the repository.
2. Settings are read from `netlify.toml`.
3. Deploy, then optionally rename the site for `https://<name>.netlify.app`.
4. Add the environment variable `SITE_URL` with that address and redeploy.

`SITE_URL` drives canonical URLs, Open Graph image links, `sitemap.xml` and `robots.txt`. Without it (and without a host-provided address) they point to `https://example.com`.

Check your host's current free-plan terms, especially if the studio becomes commercial.
