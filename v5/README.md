# Fren One email signatures (v5)

Three designs built from one template:

| File suffix | Design |
| --- | --- |
| `a-clean` | Headshot, orange rule, text |
| `b-banner` | Same, with the dark Fren One banner underneath |
| `c-dark-card` | Everything on the brand dark, bars along the bottom |

`preview.png` shows all three in light mode, an approximation of dark mode on phones, and at phone width.

## Add a teammate

1. Add an entry to `people` in `team.json` (`slug`, `name`, `title`, `email`, optional `phone`, `linkedin`, `photo`).
2. For a headshot, put the source image in `src/photos/`, add a `photo` element for it in `gen-assets.html` and to the list in `gen-assets.js`, then run `node gen-assets.js`. Leave `photo` empty to use the F1 badge instead.
3. Run `python3 build.py`. The signatures land in `out/`.
4. Run `python3 preview.py <slug> && node shot.js preview.html preview.png` to check the result.

Company name, address, website and tagline are in `team.json` under `company`.

## Install in Gmail

1. Open the HTML file from `out/` in Chrome.
2. Select all (Cmd+A) and copy (Cmd+C).
3. Gmail, Settings, See all settings, General, Signature: create a signature, paste, save.

The images are served from this repository (`v5/assets/` on `main`), so they only load once this folder is on `main`.

## Why it is built this way

Gmail, Apple Mail and Outlook strip style sheets and web fonts, so the markup uses tables, inline styles and hosted PNGs at twice their display size. The font stack starts with Poppins and falls back to Helvetica or Arial for everyone who does not have it installed. Images that sit on the dark brand color carry their own background, so they hold up when a phone switches the mail to dark mode.
