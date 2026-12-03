# Fren One email signatures (v5)

One template, one team design: headshot, orange rule, contact details and the dark Fren One banner. The ready-to-paste signatures are in `out/`, one file per person. `preview.png` shows the whole team, plus an approximation of dark mode on phones and a phone-width view.

Two alternate designs are kept in the template: `a-clean` (no banner) and `c-dark-card` (everything on a dark card). Build one with `python3 build.py --design a-clean`; it lands in `out/alternates/`.

## Add a teammate

1. Add an entry to `people` in `team.json` (`slug`, `name`, `title`, `email`, optional `phone` and `linkedin`).
2. For a headshot, save a square photo as `src/photos/<slug>.png`, set `"photo": true` and run `node gen-assets.js`. With `"photo": false` the F1 badge is used instead.
3. Run `python3 build.py`. The signature lands in `out/<slug>.html`.
4. Run `python3 preview.py && node shot.js preview.html preview.png` to check the result.

Company name, address, website and tagline are in `team.json` under `company`.

## Install in Gmail

1. Open your file from `out/` in Chrome.
2. Select all (Cmd+A) and copy (Cmd+C).
3. Gmail, Settings, See all settings, General, Signature: create a signature, paste, save.

The images are served from this repository (`v5/assets/` on `main`), so they only load once this folder is on `main`.

## Why it is built this way

Gmail, Apple Mail and Outlook strip style sheets and web fonts, so the markup uses tables, inline styles and hosted PNGs at twice their display size. The font stack starts with Poppins and falls back to Helvetica or Arial for everyone who does not have it installed. Images that sit on the dark brand color carry their own background, so they hold up when a phone switches the mail to dark mode.
