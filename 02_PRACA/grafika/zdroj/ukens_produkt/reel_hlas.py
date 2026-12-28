#!/usr/bin/env python3
"""Ukens produkt — Reel 9:16 z videa s nahovoreným hlasom: celé video + zvuk ostávajú,
pridajú sa titulky, na záverečnom zábere produktu cenový panel a posledný záber sa podrží (zmrazí),
aby sa cena dala prečítať (zvuk sa na konci stlmí).
Použitie: python3 reel_hlas.py <video.mp4> <vystup.mp4> --cena-od=12 --zmrazit=2.5 \
          --cena="−20 %|119,20 kr|før 149 kr|t.o.m. fredag 11. desember|isokor-skandinavia.no" \
          "0-3.9:Text" "3.9-8:Text" ... ["12-99:Text@top"]
--cena-y=<px> posunie cenový panel (predvolene 1290 = dole; 190 = hore)."""
import subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
BOLD, EX, MED = ("/usr/share/fonts/opentype/inter/Inter-Bold.otf", "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",
                 "/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf")
GREEN, CREAM, RED = (31, 77, 54), (251, 248, 242), (200, 55, 45)
opts = {a.split("=", 1)[0]: a.split("=", 1)[1] for a in sys.argv[3:] if a.startswith("--")}
caps = []
for a in sys.argv[3:]:
    if a.startswith("--"): continue
    rng, txt = a.split(":", 1); s, e = rng.split("-")
    pos = "top" if txt.endswith("@top") else "low"
    caps.append((float(s), float(e), txt.removesuffix("@top"), pos))
src, out = sys.argv[1], sys.argv[2]
cena_od, zmraz = float(opts.get("--cena-od", 0)), float(opts.get("--zmrazit", 0))
tmp = tempfile.mkdtemp()
dlzka = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                             capture_output=True, text=True).stdout)
total = dlzka + zmraz


def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]


def caption(text, pos, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(BOLD, 68); lines = wrap(d, text, f, W - 240); lh = 86
    bh = len(lines) * lh + 60; bw = max(d.textlength(l, font=f) for l in lines) + 96
    y0 = 230 if pos == "top" else int(H * 0.68)
    d.rounded_rectangle([(W - bw) / 2, y0, (W + bw) / 2, y0 + bh], 28, fill=CREAM + (240,))
    for i, l in enumerate(lines):
        d.text((W / 2, y0 + 30 + i * lh + lh / 2), l, font=f, fill=GREEN, anchor="mm")
    im.save(path)


def cena_panel(spec, path):
    pct, na, foer, slutt, url = spec.split("|")
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y0 = int(opts.get("--cena-y", 1290)); x0, x1, y1 = 70, W - 70, y0 + 430
    d.rounded_rectangle([x0, y0, x1, y1], 36, fill=CREAM + (246,))
    r = 125; cx, cy = x0 + 40 + r, y0 + 40 + r
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
    d.text((cx, cy - 10), pct, font=ImageFont.truetype(EX, 62), fill="white", anchor="mm")
    d.text((cx, cy + 58), "HELE UKEN", font=ImageFont.truetype(BOLD, 26), fill="white", anchor="mm")
    tx = cx + r + 45
    d.text((tx, y0 + 70), na, font=ImageFont.truetype(EX, 104), fill=GREEN, anchor="lt")
    fw = ImageFont.truetype(MED, 44); d.text((tx, y0 + 196), foer, font=fw, fill=(107, 127, 113), anchor="lt")
    tw = d.textlength(foer, font=fw); d.line([tx, y0 + 222, tx + tw, y0 + 222], fill=(107, 127, 113), width=4)
    d.text((W / 2, y0 + 345), slutt, font=ImageFont.truetype(BOLD, 42), fill=RED, anchor="mm")
    d.text((W / 2, y0 + 398), url, font=ImageFont.truetype(BOLD, 40), fill=GREEN, anchor="mm")
    im.save(path)


inputs = ["-i", src]
flt = [f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,format=yuv420p,tpad=stop_mode=clone:stop_duration={zmraz}[v0]"]
last, n = "v0", 1
for i, (a, b, t, pos) in enumerate(caps):
    p = f"{tmp}/c{i}.png"; caption(t, pos, p); inputs += ["-i", p]
    flt.append(f"[{last}][{n}:v]overlay=0:0:enable='between(t,{a},{min(b, total)})'[v{n}]"); last = f"v{n}"; n += 1
if "--cena" in opts:
    p = f"{tmp}/cena.png"; cena_panel(opts["--cena"], p); inputs += ["-i", p]
    flt.append(f"[{last}][{n}:v]overlay=0:0:enable='gte(t,{cena_od})'[v{n}]"); last = f"v{n}"; n += 1
flt.append(f"[0:a]apad=pad_dur={zmraz},afade=t=out:st={dlzka - 0.8}:d={0.8 + zmraz * 0.6}[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(flt), "-map", f"[{last}]", "-map", "[a]",
                "-t", str(total), "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ar", "44100",
                "-movflags", "+faststart", out], check=True)
print(out, round(total, 1), "s")
