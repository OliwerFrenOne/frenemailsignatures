#!/usr/bin/env python3
"""Renders preview.html: every teammate in the team design on a light mail
background, plus the first person in an approximation of Gmail's dark mode and
at phone width. Uses the local images in assets/.

    python3 preview.py && node shot.js preview.html preview.png
"""
import json, pathlib
import build as B

ROOT = pathlib.Path(__file__).parent
data = json.loads((ROOT / "team.json").read_text())
c, people = data["company"], data["people"]
fn = B.DESIGNS[B.DESIGN]

def darkmode(h):
    # Gmail's mobile dark mode lightens dark text and leaves images alone.
    return (h.replace(f"color:{B.INK}", "color:#E6E6EA").replace(f"color:{B.MUTED}", "color:#A3A3B8")
             .replace("color:#C8C8D0", "color:#55555F"))  # separators

def mail(p, dark=False, width=None):
    sig = fn(p, c, "assets")
    if dark:
        sig = darkmode(sig)
    # Poppins is not installed for most recipients, so show the fallback they get.
    sig = sig.replace(B.FONT, "Arial,sans-serif")
    bg, fg = ("#1F1F1F", "#E6E6EA") if dark else ("#FFFFFF", "#222222")
    w = f"width:{width}px;padding:18px 16px 22px;" if width else ""
    return f'''<div class="mail" style="background:{bg};{w}">
<div style="font-family:Arial,sans-serif;font-size:14px;line-height:21px;color:{fg};padding-bottom:18px;">Sounds good, talk Thursday.<br><br>Best,<br>{p["name"].split()[0]}</div>
{sig}
</div>'''

team = "".join(f'<div class="col"><div class="cap">{p["name"]}</div>{mail(p)}</div>' for p in people)
first = people[0]
(ROOT / "preview.html").write_text(f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Fren One email signatures - preview</title>
<style>
body{{margin:0;padding:40px 44px 34px;background:#F1F1F4;font-family:Inter,Helvetica,Arial,sans-serif;color:#131212;width:1070px}}
h1{{font-size:22px;margin:0 0 4px;font-weight:650}} h2{{font-size:15px;margin:30px 0 12px;font-weight:650}}
.sub{{font-size:13px;color:#686880;margin-bottom:22px}}
.row{{display:flex;flex-wrap:wrap;gap:22px 30px;align-items:flex-start}} .col{{flex:none}}
.cap{{font-size:11px;letter-spacing:.6px;text-transform:uppercase;color:#8a8aa0;margin-bottom:6px;font-weight:600}}
.mail{{box-sizing:border-box;width:520px;padding:22px 24px 26px;border-radius:14px;border:1px solid #E1E1E8;overflow:hidden}}
</style></head><body>
<h1>Fren One email signatures</h1>
<div class="sub">Shown in Helvetica/Arial, which is what most recipients see. Anyone with Poppins installed sees Poppins.</div>
<div class="row">{team}</div>
<h2>Dark mode and phone width</h2>
<div class="row">
<div class="col"><div class="cap">Dark mode on phones (approximation)</div>{mail(first, dark=True)}</div>
<div class="col"><div class="cap">Small phone, 360px wide</div>{mail(first, width=360)}</div>
</div>
</body></html>''')
