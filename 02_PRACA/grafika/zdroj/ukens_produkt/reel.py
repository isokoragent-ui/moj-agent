#!/usr/bin/env python3
"""Ukens produkt — Reel 9:16 z Lukovho videa: titulky + záverečná karta (story grafika) + hudba.
Použitie: python3 reel.py <video.mp4> <koniec_klipu_s> <story.jpg> <vystup.mp4> "0-3:Text" "3-6.5:Text" ...
Hudba: ../../hytteservice/hudba.py (vlastná, bez licencie).
Prepínač --povodny-zvuk: ponechá zvuk/melódiu z videa (karta sa skráti, aby video nebolo dlhšie než originál)."""
import subprocess, sys, os, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H, END = 1080, 1920, 4.5
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
GREEN, CREAM = (31, 77, 54), (251, 248, 242)
POV = "--povodny-zvuk" in sys.argv
sys.argv = [a for a in sys.argv if a != "--povodny-zvuk"]
src, cut, story, out = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
if POV:
    dlzka = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
    END = min(END, dlzka - cut + 0.4)
caps = [(float(a), float(b), t) for x in sys.argv[5:] for (a, b), t in [(x.split(":", 1)[0].split("-"), x.split(":", 1)[1])]]
tmp = tempfile.mkdtemp()
here = os.path.dirname(os.path.abspath(__file__))


def caption_png(text, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(BOLD, 70)
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= W - 240: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur)
    lh = 88; bh = len(lines) * lh + 64; y0 = int(H * 0.70)
    bw = max(d.textlength(l, font=f) for l in lines) + 96
    d.rounded_rectangle([(W - bw) / 2, y0, (W + bw) / 2, y0 + bh], 28, fill=CREAM + (240,))
    for i, l in enumerate(lines):
        d.text((W / 2, y0 + 32 + i * lh + lh / 2), l, font=f, fill=GREEN, anchor="mm")
    im.save(path)


inputs, flt = ["-i", src, "-loop", "1", "-t", str(END), "-i", story], []
flt.append(f"[0:v]trim=0:{cut},setpts=PTS-STARTPTS,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,format=yuv420p[v0]")
last = "v0"
for i, (a, b, t) in enumerate(caps):
    p = f"{tmp}/c{i}.png"; caption_png(t, p)
    inputs += ["-i", p]
    flt.append(f"[{last}][{i + 2}:v]overlay=0:0:enable='between(t,{a},{b})'[v{i + 1}]"); last = f"v{i + 1}"
flt.append(f"[1:v]scale={W}:{H},zoompan=z='1+0.0006*on':d={int(END * 30)}:s={W}x{H}:fps=30,format=yuv420p,setpts=PTS-STARTPTS[end]")
flt.append(f"[{last}][end]xfade=transition=fade:duration=0.4:offset={cut - 0.4}[v]")
total = cut + END - 0.4
if POV:
    amap = "0:a"
else:
    wav = f"{tmp}/hudba.wav"
    subprocess.run(["python3", os.path.join(here, "../../hytteservice/hudba.py"), wav, str(total + 0.5)], check=True)
    inputs += ["-i", wav]
    amap = f"{len(caps) + 2}:a"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(flt), "-map", "[v]", "-map", amap,
                "-af", f"afade=t=out:st={total - 1.2}:d=1.2", "-t", str(total), "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], check=True)
print(out, round(total, 1), "s")
