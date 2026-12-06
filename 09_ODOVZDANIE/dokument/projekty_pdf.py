#!/usr/bin/env python3
"""Prehľad projektov na tlač: z 09_ODOVZDANIE/projekty/*.md → HTML → PDF (Playwright).
Použitie: python3 09_ODOVZDANIE/dokument/projekty_pdf.py  → 09_ODOVZDANIE/Prehlad_projektov.pdf"""
import re, html, subprocess, pathlib, datetime
K = pathlib.Path(__file__).resolve().parents[2]
P = K / "09_ODOVZDANIE/projekty"
PORADIE = ["eshop", "marketing", "uctovnictvo", "hytteservice", "b2b", "hugsa", "skredderstuen", "majetok"]
IKONY = {"eshop": "🛒", "marketing": "📣", "uctovnictvo": "🧾", "hytteservice": "🏡", "b2b": "🤝", "hugsa": "🧩", "skredderstuen": "🧵", "majetok": "📚"}

def md(s):
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s

def sekcia(t, nazov):
    m = re.search(r"^## " + re.escape(nazov) + r".*?\n(.*?)(?=^## |^ĎALŠÍ KROK|\Z)", t, re.S | re.M)
    return m.group(1).strip() if m else ""

projekty = []
for p in PORADIE + sorted(x.stem for x in P.glob("*.md") if x.stem not in PORADIE):
    f = P / f"{p}.md"
    if not f.exists(): continue
    t = f.read_text()
    nazov = re.search(r"^# Projekt: (.*)$", t, re.M).group(1)
    co = re.search(r"- \*\*Čo:\*\* (.*)", t).group(1)
    subory = re.search(r"- \*\*Súbory:\*\* (.*)", t)
    nedok = []
    for r in sekcia(t, "Nedokončené").split("\n"):
        r = r.strip()
        if not re.match(r"^(\d+\.|-)\s", r): continue
        b = re.search(r"\*\*(.+?)\*\*", r)
        txt = b.group(1) if b else re.sub(r"^(\d+\.|-)\s*", "", r)[:90]
        nedok.append(re.sub(r"^[^\wÀ-ž]+", "", txt).rstrip(":"))
    hot = [re.sub(r"^-\s*", "", r) for r in sekcia(t, "Hotové").split("\n") if r.startswith("- ")]
    dk = re.search(r"^ĎALŠÍ KROK: (.*)$", t, re.M)
    projekty.append(dict(id=p, nazov=nazov, co=co, subory=subory.group(1) if subory else "", nedok=nedok, hot=hot, dk=dk.group(1) if dk else ""))

dnes = datetime.date.today().strftime("%-d. %-m. %Y")
riadky = "".join(f"<tr><td class=i>{IKONY.get(x['id'],'•')}</td><td><b>{md(x['nazov'])}</b><br><span class=c>/projekt {x['id']}</span></td><td>{md(x['co'])}</td></tr>" for x in projekty)
strany = ""
for x in projekty:
    strany += f"""<section class=page><div class=hd><span class=ik>{IKONY.get(x['id'],'•')}</span><div><h2>{md(x['nazov'])}</h2>
<div class=cmd>Otvoriť v okne: <b>/projekt {x['id']}</b></div></div></div>
<h3>Čoho sa týka</h3><p>{md(x['co'])}</p>
{f'<p class=sub><b>Súbory:</b> {md(x["subory"])}</p>' if x['subory'] else ''}
<h3>Otvorené úlohy</h3><ul class=chk>{''.join(f'<li>{md(n)}</li>' for n in x['nedok']) or '<li>(nič)</li>'}</ul>
<h3>Ďalší krok</h3><p class=dk>{md(x['dk'])}</p>
<h3>Hotové (súhrn)</h3><ul>{''.join(f'<li>{md(h)}</li>' for h in x['hot'])}</ul>
<h3>Moje poznámky</h3><div class=lines></div></section>"""
doc = f"""<!doctype html><html lang=sk><head><meta charset=utf-8><title>Prehľad projektov</title>
<link href="https://fonts.googleapis.com/css2?family=Assistant:wght@400;600;700;800&family=DM+Serif+Display&display=block" rel=stylesheet>
<style>@page{{size:A4;margin:15mm 15mm 14mm}}*{{box-sizing:border-box}}body{{font-family:Assistant,sans-serif;color:#1d2a22;font-size:10.5pt;line-height:1.4;margin:0}}
h1{{font-family:'DM Serif Display',serif;font-weight:400;color:#1f4d36;font-size:30pt;margin:0 0 2mm}}h2{{font-family:'DM Serif Display',serif;font-weight:400;color:#1f4d36;font-size:21pt;margin:0}}
h3{{font-size:11pt;color:#1f4d36;margin:5mm 0 1.5mm;border-bottom:1.5px solid #eef3ec;padding-bottom:1mm}}p{{margin:1mm 0}}
.lead{{color:#5d6f63;font-size:11.5pt}}table{{width:100%;border-collapse:collapse;margin-top:5mm}}td{{padding:1.8mm 2.5mm;border-bottom:1px solid #dfe7dc;vertical-align:top}}td.i{{font-size:16pt;width:10mm}}.c{{font-size:9pt;color:#5d6f63;font-family:monospace}}
.how{{background:#eef3ec;border-radius:3mm;padding:3mm 5mm;margin-top:4mm}}.how li{{margin:1mm 0}}
.page{{break-before:page}}.hd{{display:flex;gap:4mm;align-items:center;margin-bottom:2mm}}.ik{{font-size:26pt}}.cmd{{font-size:10pt;color:#5d6f63}}.cmd b{{font-family:monospace;color:#1f4d36}}
.sub{{font-size:9pt;color:#5d6f63}}code{{font-size:8.5pt;background:#f3f6f2;padding:0 1mm;border-radius:1mm}}ul{{margin:1mm 0;padding-left:5mm}}li{{margin:.8mm 0}}
ul.chk{{list-style:none;padding-left:0}}ul.chk li{{margin:.4mm 0}}ul.chk li:before{{content:'☐ ';color:#1f4d36;font-size:12pt}}.dk{{background:#fff4ef;border-left:4px solid #c8372d;padding:2mm 3mm;border-radius:1.5mm}}
.page{{height:266mm;display:flex;flex-direction:column;overflow:hidden}}.lines{{flex:1;min-height:22mm;background:repeating-linear-gradient(to bottom,transparent 0,transparent 7.5mm,#c9d5c6 7.5mm,#c9d5c6 7.8mm)}}.foot{{margin-top:6mm;font-size:8.5pt;color:#5d6f63}}</style></head><body>
<h1>Prehľad projektov</h1><p class=lead>Ako má agent rozdelenú pamäť · stav k {dnes}</p>
<table>{riadky}</table>
<div class=how><b>Ako to funguje</b><ul>
<li>Na začiatku okna napíš, čoho sa týka — napr. <b>/projekt marketing</b> alebo „ideme na faktúry“. Agent si načíta len ten projekt.</li>
<li>Na konci okna <b>/odovzdaj</b> — agent zapíše stav do projektu a do spoločného prehľadu len jeden riadok.</li>
<li>Celkový pohľad: <b>/rano</b>, <b>/tyzden</b> alebo „sprav celkovú analýzu“ — agent prejde všetky projekty.</li>
<li>Nový projekt: povedz agentovi, čoho sa má týkať — navrhne ho a po tvojom „áno“ založí.</li></ul></div>
<p class=foot>Generované z <code>09_ODOVZDANIE/projekty/</code> · nová verzia: <code>python3 09_ODOVZDANIE/dokument/projekty_pdf.py</code></p>
{strany}</body></html>"""
out_html = K / "09_ODOVZDANIE/dokument/prehlad_projektov.html"; out_html.write_text(doc)
pdf = K / "09_ODOVZDANIE/Prehlad_projektov.pdf"
subprocess.run(["node", "-e", f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{out_html}');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);await p.pdf({{path:'{pdf}',format:'A4',printBackground:true,preferCSSPageSize:true}});await b.close()}})()"""], check=True)
print(pdf)
