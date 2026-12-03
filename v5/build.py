#!/usr/bin/env python3
"""Builds the Fren One email signatures.

    python3 build.py

Reads team.json and writes one HTML file per person into out/, in the team
design (DESIGN below). To add a teammate, add an entry to "people" in team.json
and run again; see README.md for headshots.

    python3 build.py --design a-clean     # one of the alternate designs, into out/alternates/

Rules the markup follows so it survives Gmail, Apple Mail and Outlook:
tables only, every style inline, images are hosted PNGs with fixed sizes,
no web fonts (Poppins shows only where it is installed, Helvetica/Arial elsewhere).
"""
import html
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).parent
# Where the images are served from. Gmail fetches them once and caches them.
ASSET_BASE = "https://raw.githubusercontent.com/OliwerFrenOne/frenemailsignatures/main/v5/assets"

FONT = "Poppins,'Helvetica Neue',Helvetica,Arial,sans-serif"
ORANGE = "#FFB637"   # brand orange, used as the accent rule
INK = "#121212"
MUTED = "#686880"
DARK = "#131212"     # card and banner background
LAVENDER = "#C9C9FF"
DARK_MUTED = "#9494AC"
T = 'cellpadding="0" cellspacing="0" border="0" role="presentation"'
e = html.escape


def icon(base, name):
    return (f'<td valign="middle" style="padding-right:6px;"><img src="{base}/{name}.png" width="16" height="16" alt="" '
            f'style="display:block;width:16px;height:16px;border:0;"></td>')


def contact_lines(p, c, base, color, sep_color):
    """Two short rows, so nothing has to wrap on a phone:
    how to reach the person, then where to find the company and their profile.
    Each entry gets a small icon; the separator sits in its own cell."""
    cell = f'font-family:{FONT};font-size:13px;line-height:20px;color:{color};white-space:nowrap;'
    link = f"color:{color};text-decoration:none;"
    sep = f'<td valign="middle" style="{cell}color:{sep_color};padding:0 9px;">|</td>'

    def entry(icon_name, href, label):
        return icon(base, icon_name) + f'<td valign="middle" style="{cell}"><a href="{href}" style="{link}">{label}</a></td>'

    first = [entry("icon-email", f'mailto:{e(p["email"])}', e(p["email"]))]
    if p.get("phone"):
        tel = "".join(ch for ch in p["phone"] if ch.isdigit() or ch == "+")
        first.append(f'<td valign="middle" style="{cell}"><a href="tel:{tel}" style="{link}">{e(p["phone"]).replace(" ", "&nbsp;")}</a></td>')
    second = [entry("icon-web", e(c["website_url"]), e(c["website_label"]))]
    if p.get("linkedin"):
        second.append(entry("icon-linkedin", e(p["linkedin"]), "LinkedIn"))
    row = lambda cells: f'<table {T} style="border-collapse:collapse;"><tr>{sep.join(cells)}</tr></table>'
    return row(first), row(second)


def avatar(p, base, size):
    src = f'{base}/photo-{p["slug"]}.png' if p.get("photo") else f"{base}/f1-badge.png"
    radius = "50%" if p.get("photo") else "25%"
    return (f'<img src="{src}" width="{size}" height="{size}" alt="{e(p["name"])}" '
            f'style="display:block;width:{size}px;height:{size}px;border:0;border-radius:{radius};">')


def text_block(p, c, base, dark):
    name, sub, body, fine = (("#FFFFFF", LAVENDER, "#FFFFFF", DARK_MUTED) if dark
                             else (INK, MUTED, INK, MUTED))
    sep = "#4A4A52" if dark else "#C8C8D0"
    line1, line2 = contact_lines(p, c, base, body, sep)
    address = "<br>".join(e(line) for line in c["address"])
    badge = "" if dark else (
        f'<td valign="middle" style="padding-right:6px;"><img src="{base}/f1-badge-sm.png" width="16" height="16" alt="" '
        f'style="display:block;width:16px;height:16px;border:0;"></td>')
    return f'''<table {T} style="border-collapse:collapse;">
<tr><td style="font-family:{FONT};font-size:16px;line-height:22px;font-weight:600;color:{name};">{e(p["name"])}</td></tr>
<tr><td style="font-family:{FONT};font-size:13px;line-height:19px;color:{sub};">{e(p["title"])}</td></tr>
<tr><td style="padding-top:9px;">{line1}</td></tr>
<tr><td style="padding-top:3px;">{line2}</td></tr>
<tr><td style="padding-top:10px;"><table {T} style="border-collapse:collapse;"><tr>{badge}<td valign="middle" style="font-family:{FONT};font-size:11px;line-height:16px;font-weight:600;color:{body};">{e(c["legal_name"])}</td></tr></table></td></tr>
<tr><td style="font-family:{FONT};font-size:11px;line-height:16px;color:{fine};padding-top:2px;">{address}</td></tr>
</table>'''


def person_row(p, c, base, dark):
    return f'''<table {T} style="border-collapse:collapse;">
<tr>
<td valign="top" style="padding:2px 16px 0 0;">{avatar(p, base, 72)}</td>
<td valign="top" style="border-left:2px solid {ORANGE};padding:0 0 0 16px;">
{text_block(p, c, base, dark)}
</td>
</tr>
</table>'''


def strip(c, base, name, alt):
    return (f'<a href="{e(c["website_url"])}" style="text-decoration:none;"><img src="{base}/{name}" width="420" height="60" alt="{e(alt)}" '
            f'style="display:block;width:100%;max-width:420px;height:auto;border:0;"></a>')


def design_a(p, c, base):
    """Clean: headshot, orange rule, text. No banner."""
    return person_row(p, c, base, dark=False)


def design_b(p, c, base):
    """Clean plus the dark Fren One banner underneath."""
    alt = f'Fren One. {c["tagline"]}'
    return f'''<table {T} style="border-collapse:collapse;">
<tr><td style="padding-bottom:14px;">
{person_row(p, c, base, dark=False)}
</td></tr>
<tr><td style="font-size:0;line-height:0;">{strip(c, base, "banner.png", alt)}</td></tr>
</table>'''


def design_c(p, c, base):
    """Dark card: everything on the brand dark, bars along the bottom."""
    alt = f'Fren One. {c["tagline"]}'
    return f'''<table {T} width="420" style="border-collapse:collapse;width:100%;max-width:420px;">
<tr><td style="font-size:0;line-height:0;"><img src="{base}/card-top.png" width="420" height="20" alt="" style="display:block;width:100%;max-width:420px;height:auto;border:0;"></td></tr>
<tr><td bgcolor="{DARK}" style="background-color:{DARK};padding:2px 22px 6px 22px;">
{person_row(p, c, base, dark=True)}
</td></tr>
<tr><td style="font-size:0;line-height:0;">{strip(c, base, "card-bottom.png", alt)}</td></tr>
</table>'''


DESIGNS = {"a-clean": design_a, "b-banner": design_b, "c-dark-card": design_c}
DESIGN = "b-banner"  # the team design, picked by Oliwer on 2026-12-03


def page(title, body):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{e(title)}</title>
</head>
<body style="margin:24px;background:#ffffff;">
<!-- signature starts -->
{body}
<!-- signature ends -->
</body>
</html>
'''


def build(design=DESIGN, base=ASSET_BASE):
    data = json.loads((ROOT / "team.json").read_text())
    c = data["company"]
    outdir = ROOT / "out" if design == DESIGN else ROOT / "out" / "alternates"
    outdir.mkdir(parents=True, exist_ok=True)
    written = []
    for p in data["people"]:
        name = p["slug"] if design == DESIGN else f'{p["slug"]}-{design}'
        f = outdir / f"{name}.html"
        f.write_text(page(f'Email signature - {p["name"]}', DESIGNS[design](p, c, base)))
        written.append(f)
    return written


if __name__ == "__main__":
    design = sys.argv[sys.argv.index("--design") + 1] if "--design" in sys.argv else DESIGN
    for f in build(design):
        print(f.relative_to(ROOT), f.stat().st_size, "bytes")
