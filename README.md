# Bilan — personal services site

Clean, minimal portfolio and services site for Valentyn Bilan (web design, development, AI assistants).

- Pure HTML + CSS + vanilla JS, no frameworks or libraries
- Strict 12-column grid: 80px side margins and 20px gutters at 1920px, scaling fluidly (press **G** or use the footer "Grid 12" button to show the overlay)
- Bilingual: English (default) / Ukrainian, switcher in the header, choice remembered
- Self-hosted fonts: Inter Tight (variable), Instrument Serif Italic, Cormorant Garamond Italic (for Cyrillic)
- Palette: `#060606` background, greys, accent `#c5d6e3`

## Structure

```
index.html   markup + CSS (per section)
app.js       language switch, hero word rotator, chat demo, tech cards, nav indicator, reveal, grid overlay
fonts/       woff2 subsets (Latin + Cyrillic)
assets/      photo (WebP)
```

## To edit

- Prices: services rows in `index.html` (EN) and `s*.pr` keys in `app.js` (UA)
- Ukrainian texts: the `UK` object in `app.js`
- Rotating hero words: `ROT` in `app.js`
- Tech cards: `TECH` in `app.js`
- Contact form: hook `#lead` submit in `app.js` to your Telegram bot or backend

## Deploy

GitHub Pages: Settings → Pages → Deploy from branch → `main` / root.

## Version 2 (`/v2`)

Same sections as v1, with its own identity: saturated blue accent `#6aa6ff`, a hero where the service word is typed in an editor-style selection next to a live config card, a bigger About section, card-style FAQ, and a large fill-in-the-blanks contact form. Self-contained folder: `v2/index.html`, `v2/app.js`, `v2/fonts`, `v2/assets`.

## Leads, stats & reports (Telegram)

- `v2/send.php` — contact form → Telegram group, saved for reports. `v2/t.php` — cookie-less page views and "write me" clicks (no IP, no cookies).
- `v2/report.php` — weekly report every Monday 09:00 (Kyiv) and monthly report on the first Monday of the month. Triggered by `.github/workflows/reports.yml` (+ fallback from `t.php`).
- Secrets (GitHub → Settings → Secrets → Actions): `TG_BOT_TOKEN` (required), `TG_CHAT_ID` (optional — the group is detected automatically), `DEEPL_AUTH_KEY` (optional, Ukrainian texts via DeepL).
- Variables (GitHub → Settings → Variables → Actions): `CLARITY_ID`, `GA4_ID` (optional analytics).
- Data lives on the server in `_data/` (never served, never in git).

## Build order after content changes

`python3 tools/build_pages.py` (service pages & blog) → `python3 tools/shared.py` (header, menu, contact, footer everywhere) → `python3 tools/seo_i18n.py` (SEO, /uk/, sitemap). The deploy runs DeepL + `seo_i18n.py` automatically.
