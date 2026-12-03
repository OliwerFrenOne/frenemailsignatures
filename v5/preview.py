#!/usr/bin/env python3
"""Renders preview.html: every design on a light mail background, an approximation
of Gmail's dark mode, and a narrow phone width. Uses the local images in assets/."""
import json, pathlib, sys
import build as B

ROOT = pathlib.Path(__file__).parent
data = json.loads((ROOT / "team.json").read_text())
c = data["company"]
p = next(x for x in data["people"] if x["slug"] == (sys.argv[1] if len(sys.argv) > 1 else data["people"][0]["slug"]))
LABELS = {"a-clean": ("A", "Clean", "Headshot, orange rule, text. One tiny image besides the photo."),
          "b-banner": ("B", "Clean + banner", "Same as A with the dark Fren One banner underneath."),
          "c-dark-card": ("C", "Dark card", "Everything on the brand dark, bars along the bottom.")}

def darkmode(h):
    # Gmail's mobile dark mode lightens dark text and leaves images alone.
    return (h.replace(f"color:{B.INK}", "color:#E6E6EA").replace(f"color:{B.MUTED}", "color:#A3A3B8")
             .replace("color:#C8C8D0", "color:#55555F"))

def mail(sig, dark=False, width=None):
    bg, fg = ("#1F1F1F", "#E6E6EA") if dark else ("#FFFFFF", "#222222")
    w = f"width:{width}px;padding:18px 16px 22px;" if width else ""
    # Poppins is not installed for most recipients, so show the fallback they get.
    sig = sig.replace(B.FONT, "Arial,sans-serif")
    return f'''<div class="mail" style="background:{bg};{w}">
<div style="font-family:Helvetica,Arial,sans-serif;font-size:14px;line-height:21px;color:{fg};padding-bottom:18px;">Sounds good, talk Thursday.<br><br>Best,<br>{p["name"].split()[0]}</div>
{sig}
</div>'''

rows = []
for key, fn in B.DESIGNS.items():
    letter, name, note = LABELS[key]
    sig = fn(p, c, "assets")
    rows.append(f'''<section>
<div class="head"><span class="letter">{letter}</span><span class="name">{name}</span><span class="note">{note}</span></div>
<div class="row">
<div class="col"><div class="cap">Light (Gmail on the web)</div>{mail(sig)}</div>
<div class="col"><div class="cap">Dark mode on phones (approximation)</div>{mail(darkmode(sig), dark=True)}</div>
<div class="col"><div class="cap">Small phone, 360px wide</div>{mail(sig, width=360)}</div>
</div></section>''')

(ROOT / "preview.html").write_text(f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Fren One email signatures - preview</title>
<style>
body{{margin:0;padding:40px 44px 28px;background:#F1F1F4;font-family:Inter,Helvetica,Arial,sans-serif;color:#131212;width:1560px}}
h1{{font-size:22px;margin:0 0 4px;font-weight:650}} .sub{{font-size:13px;color:#686880;margin-bottom:26px}}
section{{margin-bottom:26px}} .head{{display:flex;align-items:center;gap:10px;margin-bottom:10px}}
.letter{{display:inline-flex;width:26px;height:26px;border-radius:8px;background:#131212;color:#FFB637;font-weight:700;font-size:14px;align-items:center;justify-content:center}}
.name{{font-weight:650;font-size:16px}} .note{{font-size:13px;color:#686880}}
.row{{display:flex;gap:20px;align-items:flex-start}} .col{{flex:none}}
.cap{{font-size:11px;letter-spacing:.6px;text-transform:uppercase;color:#8a8aa0;margin-bottom:6px;font-weight:600}}
.mail{{box-sizing:border-box;width:520px;padding:22px 24px 26px;border-radius:14px;border:1px solid #E1E1E8;overflow:hidden}}
.foot{{font-size:12px;color:#686880}}
</style></head><body>
<h1>Fren One email signatures: {p["name"]}</h1>
<div class="sub">Shown in Helvetica/Arial, which is what most recipients see. Anyone with Poppins installed sees Poppins.</div>
{"".join(rows)}
</body></html>''')
