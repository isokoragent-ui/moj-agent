# Stojan na otvorené cievky nití (Skredderstuen, kurzy) — 4. 12. 2026
- Cievka (Lukova fotka `cievka_meranie.jpg`): dĺžka ~7 cm s dutinkou, Ø návinu ~3,2 cm (plná).
- Návrh v1: `navrh_stojan_v1.png` (zdroj `navrh.html`, render Playwright). Modulárne nástenné dlaždice 210×195 mm,
  5×3 kolíky Ø 7 mm / 55 mm, šikmo 20°, rozostup 42 × 65 mm, štítky s číslom farby; 4 dlaždice = 60 cievok.
  Variant na stôl: 2 dlaždice do A-rámu.
- Prečo nie „tunel“: otvorené cievky majú rôzny priemer a v tuneli nevidno odtieň → kolíky.
- Čaká: vnútorný priemer dutinky (kolík), veľkosť podložky tlačiarne → potom model na tlač (STL).

## 3D model v1 (4. 12.) — `model/`
- Generátor `model/stojan.py` (manifold3d + trimesh; `pip install manifold3d trimesh networkx lxml`), `python3 stojan.py 6 7 8`.
- Súbory na tlač: `stojan_cievky_15x_kolik{6,7,8}mm.{stl,obj,3mf}` — dlaždica 210×195 mm, výška 59 mm, 15 kolíkov,
  4 zápustné otvory na skrutky Ø4,5 mm, rámiky na štítky. Uzavretý model (watertight) overený.
- Tlač: leží na chrbte (tak je model otočený), bez podpier; kolík naklonený 20° od zvislice.
- Vizualizácia: `3d_pohlad_a.png` (4 dlaždice na stene, 60 cievok), `_b` (detail z boku), `_p` (na podložke tlačiarne).
- ⚠️ Priemer kolíka zatiaľ odhad (7 mm) — Luk zmeria otvor dutinky a vyberie 6/7/8. Najprv vytlačiť jeden kolík na skúšku.
- ⚠️ Podložka tlačiarne musí mať aspoň 215×200 mm (napr. Ender 3 220×220 stačí).
