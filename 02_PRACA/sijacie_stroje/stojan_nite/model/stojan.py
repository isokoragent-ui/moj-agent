"""Stojan na cievky nití — dlaždica 5×3 kolíky. Generuje STL/OBJ/3MF.
Použitie: python3 stojan.py [priemer_kolika_mm ...]   (predvolene 7)
Súradnice = poloha pri tlači: doska leží na podložke (Z hore), kolíky šikmo k +Y (hore na stene)."""
import sys, math, numpy as np, trimesh
from manifold3d import Manifold, CrossSection

W, H, T = 204.0, 195.0, 4.0          # doska (so zámkami 219,5 × 210,5 → podložka 220×220 stačí)
COLS = [18 + 42 * i for i in range(5)]
ROWS = [32, 97, 162]                 # päty kolíkov (rozostup 65)
ANG = 20.0                           # sklon kolíka od kolmice na stenu
PEG_L = 55.0
SEG = 48

def plate():
    r = 6
    pts = [(r, r), (W - r, r), (W - r, H - r), (r, H - r)]
    c = Manifold()
    for x, y in pts:
        c = c + Manifold.cylinder(T, r, r, SEG).translate((x, y, 0))
    return c.hull()

def peg(d):
    r = d / 2
    base = Manifold.cylinder(7, r + 3.5, r, SEG)              # spevnenie pri päte
    shaft = Manifold.cylinder(PEG_L, r, r, SEG)
    tip = Manifold.sphere(r, SEG).translate((0, 0, PEG_L))  # zaoblený koniec (rovnaký priemer — cievka prejde)
    p = base + shaft + tip
    return p.rotate((-ANG, 0, 0))   # naklonenie: koniec ide k +Y

def label_strip(y):
    # vyvýšený rámik na štítok pod radom (nalepí sa papierik / popisovač)
    return Manifold.cube((W - 12, 9, 1.2)).translate((6, y, T))

def screw_hole(x, y):
    shaft = Manifold.cylinder(T + 2, 2.3, 2.3, SEG).translate((x, y, -1))
    head = Manifold.cylinder(2.6, 2.3, 4.8, SEG).translate((x, y, T - 2.6 + 0.01))  # zápustná hlava zo strany kolíkov
    return shaft + head

# ── puzzle zámky (rovnaká dlaždica sa dá spájať do ľubovoľnej plochy) ──
NECK_W, NECK_L, HEAD_R = 7.0, 6.0, 5.5     # krčok a hlavička zámku (mm)
CLEAR = 0.2                                 # vôľa v drážke (PLA ~0,15–0,25)
TAB_X = [39.0, 165.0]                       # zámky na hornej / dolnej hrane
TAB_Y = [64.5, 129.5]                       # zámky na pravej / ľavej hrane

def knob(extra=0.0, h=T):
    neck = Manifold.cube((NECK_W + 2 * extra, NECK_L + 1 + extra, h)).translate((-(NECK_W / 2 + extra), -1, 0))
    head = Manifold.cylinder(h, HEAD_R + extra, HEAD_R + extra, SEG).translate((0, NECK_L + HEAD_R - 1.5, 0))
    return neck + head                      # smeruje k +Y od hrany (y=0)

def place(k, x, y, rot):
    return k.rotate((0, 0, rot)).translate((x, y, 0))

def joints(m):
    for x in TAB_X:
        m = m + place(knob(), x, H, 0)                                   # hore: výstupok
        m = m - place(knob(CLEAR, T + 4).translate((0, 0, -2)), x, 0, 0)  # dole: drážka
    for y in TAB_Y:
        m = m + place(knob(), W, y, -90)                                 # vpravo: výstupok
        m = m - place(knob(CLEAR, T + 4).translate((0, 0, -2)), 0, y, -90)  # vľavo: drážka
    return m

def build(d, spoj=True):
    m = plate()
    for y in ROWS:
        m = m + label_strip(y - 27)
        for x in COLS:
            m = m + peg(d).translate((x, y, T - 0.5))
    for x, y in [(39, 58), (165, 58), (39, 123), (165, 123)]:
        m = m - screw_hole(x, y)
    return joints(m) if spoj else m

def to_trimesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts), process=True)

if __name__ == "__main__":
    ds = [float(a) for a in sys.argv[1:]] or [7.0]
    for d in ds:
        tm = to_trimesh(build(d))
        name = f"stojan_cievky_15x_kolik{d:g}mm_puzzle"
        tm.export(name + ".stl"); tm.export(name + ".obj"); tm.export(name + ".3mf")
        print(name, "watertight:", tm.is_watertight, "objem cm3:", round(tm.volume / 1000, 1),
              "PLA g:", round(tm.volume / 1000 * 1.24, 0), "rozmer mm:", np.round(tm.extents, 1))
