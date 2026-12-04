"""Stojan na cievky nití — dlaždica 5×3 kolíky. Generuje STL/OBJ/3MF.
Použitie: python3 stojan.py [priemer_kolika_mm ...]   (predvolene 7)
Súradnice = poloha pri tlači: doska leží na podložke (Z hore), kolíky šikmo k +Y (hore na stene)."""
import sys, math, numpy as np, trimesh
from manifold3d import Manifold, CrossSection

W, H, T = 210.0, 195.0, 4.0          # doska
COLS = [21 + 42 * i for i in range(5)]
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

def build(d):
    m = plate()
    for y in ROWS:
        m = m + label_strip(y - 27)
        for x in COLS:
            m = m + peg(d).translate((x, y, T - 0.5))
    for x, y in [(42, 58), (168, 58), (42, 123), (168, 123)]:
        m = m - screw_hole(x, y)
    return m

def to_trimesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts), process=True)

if __name__ == "__main__":
    ds = [float(a) for a in sys.argv[1:]] or [7.0]
    for d in ds:
        tm = to_trimesh(build(d))
        name = f"stojan_cievky_15x_kolik{d:g}mm"
        tm.export(name + ".stl"); tm.export(name + ".obj"); tm.export(name + ".3mf")
        print(name, "watertight:", tm.is_watertight, "objem cm3:", round(tm.volume / 1000, 1),
              "PLA g:", round(tm.volume / 1000 * 1.24, 0), "rozmer mm:", np.round(tm.extents, 1))
