#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════════
  DODACÍ LIST — pri odovzdaní tovaru; z podpísaného listu rovno faktúra
═══════════════════════════════════════════════════════════════════════
PREČO: tovar odovzdáme, zákazník podpíše „tovar prevzal“ a až potom ide
faktúra. Dodací list je dôkaz, faktúra sa z neho spraví jedným príkazom —
rovnaké položky, nič sa neprepisuje ručne.

POUŽITIE:
    python3 _nastroje/dodaci_list.py nova [--klient <id>]   # kostra → dodacie_listy/data/<č>.json
    python3 _nastroje/dodaci_list.py 3 --kontrola           # prepočíta a vypíše
    python3 _nastroje/dodaci_list.py 3                      # → dodacie_listy/pdf/Dodaci_list_3.pdf
    python3 _nastroje/dodaci_list.py prazdny                # prázdne tlačivo na ručné vypĺňanie
    python3 _nastroje/dodaci_list.py podpisany 3            # zákazník podpísal (človek potvrdí)
    python3 _nastroje/dodaci_list.py 3 --faktura            # z PODPÍSANÉHO listu kostra faktúry (PDF až po „áno“)
    python3 _nastroje/dodaci_list.py zoznam
    ... --firma <kľúč>

DÁTA  02_PRACA/firmy/<kľúč>/dodacie_listy/data/<číslo>.json:
    {"cislo": 3, "datum": "2026-11-29", "vystavil": "Meno",
     "klient": {"meno": "...", "adresa": ["...", "..."]}, "klient_id": "...",
     "riadky": [{"popis": "Produkt 1 l", "mnozstvo": 6, "cena": 9.90, "dph": 23}],   # cena za kus bez DPH
     "bez_cien": false,           # true = list len s množstvami
     "dodane_na": "",             # nepovinné — iná adresa dodania
     "stav": "vystavený",         # vystavený / podpísaný / fakturovaný
     "faktura": null, "poznamka": ""}
"""
import json, sys
from datetime import date
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit
import firmy
import doklady as D

SEDA = colors.HexColor("#DADCDA")
TMAVA = colors.HexColor("#3A3A3A")
RIADKOV = 16
KLUC = None


def koren():
    return firmy.cesty(KLUC)["dodacie_listy"]


def vsetky_cisla():
    d = koren() / "data"
    return sorted(int(p.stem) for p in d.glob("*.json") if p.stem.isdigit()) if d.exists() else []


def nacitaj(c):
    return json.loads((koren() / "data" / f"{int(c)}.json").read_text(encoding="utf-8"))


def uloz(d):
    surove = {k: v for k, v in d.items() if k not in ("bez_dph", "dph_spolu", "spolu")}
    for r in surove.get("riadky", []):
        r.pop("suma", None)
    (koren() / "data" / f"{int(d['cislo'])}.json").write_text(json.dumps(surove, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def prepocitaj(d, n):
    chyby = []
    if not d.get("klient", {}).get("meno"):
        chyby.append("chýba odberateľ (klient.meno)")
    try:
        date.fromisoformat(d["datum"])
    except Exception:
        chyby.append("datum chýba alebo nie je RRRR-MM-DD")
    if not d.get("riadky"):
        chyby.append("list nemá žiadne riadky")
    d["bez_dph"], d["dph_spolu"], d["spolu"] = D.prepocitaj_riadky(d.get("riadky", []), d.get("datum", ""), n, chyby)
    return chyby


def text_riadku(r, T, bez_cien):
    t = r["popis"]
    mn = float(r.get("mnozstvo", 1))
    if bez_cien:
        return t + f"   ({D.suma(mn)} {T['ks']})"
    if mn != 1 or r.get("cena"):
        t += f"   ({D.suma(mn)} {T['ks']}" + (f" {T['a']} {D.suma(r['cena'])}" if r.get("cena") else "") + ")"
    return t


def kresli(d, n, cesta, prazdny=False):
    T = D.texty(n)
    W, H = A4
    c = canvas.Canvas(str(cesta), pagesize=A4)
    c.setTitle(T["dodaci_list"] + ("" if prazdny else f" {d['cislo']}")); c.setAuthor(n["nazov"])
    y = lambda t: H - t
    L, P = 40, W - 40
    c.setStrokeColor(TMAVA)

    # dodávateľ
    c.setLineWidth(0.8); c.roundRect(L, y(150), 250, 108, 6)
    c.setFont("AB", 7.5); c.drawString(L + 8, y(54), T["dodavatel"])
    logo = firmy.cesty(KLUC)["logo"]
    zac = 100
    if logo.exists():
        c.drawImage(str(logo), L + 8, y(84), width=150, height=26, preserveAspectRatio=True, anchor="w", mask="auto")
    else:
        zac = 72
    c.setFont("AB", 10); c.drawString(L + 8, y(zac), n["nazov"])
    c.setFont("A", 9)
    riadky = D.hlavicka_firmy(n) + ([f"{T['tel']} {n['telefon']}"] if n.get("telefon") else [])
    for i, r in enumerate(riadky[:int((145 - zac - 4) // 10.5)]):
        c.drawString(L + 8, y(zac + 13 + i * 10.5), r)

    # nadpis + číslo / dátum / vystavil
    farba = (n.get("vzhlad") or {}).get("farba")
    c.setFillColor(colors.HexColor(farba) if farba else colors.black)
    c.setFont("AB", 24); c.drawRightString(P, y(68), T["dodaci_list"]); c.setFillColor(colors.black)
    bx, bw = P - 200, 200
    c.setLineWidth(0.8); c.rect(bx, y(160), bw, 72)
    for i, (nad, hod) in enumerate(((T["cislo"], "" if prazdny else str(d["cislo"])),
                                    (T["datum"], "" if prazdny else D.datum(d["datum"])),
                                    (T["vystavil"], "" if prazdny else d.get("vystavil", "")))):
        top = 88 + i * 24
        if i: c.line(bx, y(top), P, y(top))
        c.setFont("AB", 7); c.drawString(bx + 6, y(top + 9), nad)
        c.setFont("A", 11); c.drawString(bx + 70, y(top + 17), hod)

    # odberateľ
    k = {} if prazdny else d.get("klient", {})
    c.setFillColor(SEDA); c.roundRect(L, y(268), 250, 108, 6, stroke=1, fill=1); c.setFillColor(colors.black)
    c.setFont("AB", 7.5); c.drawString(L + 8, y(172), T["odberatel"])
    if k:
        c.setFont("AB", 10.5); c.drawString(L + 8, y(192), k["meno"])
        c.setFont("A", 10)
        for i, r in enumerate(k.get("adresa", [])):
            c.drawString(L + 8, y(207 + i * 13), r)
    else:
        c.setStrokeColor(colors.HexColor("#9A9A9A")); c.setLineWidth(0.4)
        for i in range(4):
            c.line(L + 8, y(198 + i * 20), L + 242, y(198 + i * 20))
        c.setStrokeColor(TMAVA)
    if not prazdny and d.get("dodane_na"):
        c.setFont("AB", 7.5); c.drawString(bx, y(182), T["dodane_na"])
        c.setFont("A", 9.5)
        for i, r in enumerate(simpleSplit(d["dodane_na"], "A", 9.5, bw)):
            c.drawString(bx, y(196 + i * 12), r)

    # tabuľka
    Tp, rh = 290, 22
    kx = P - 95
    bez_cien = (not prazdny) and d.get("bez_cien")
    c.setLineWidth(1.2); c.rect(L, y(Tp + rh * (RIADKOV + 1)), P - L, rh * (RIADKOV + 1))
    c.setLineWidth(0.8); c.line(L, y(Tp + rh), P, y(Tp + rh)); c.line(kx, y(Tp), kx, y(Tp + rh * (RIADKOV + 1)))
    c.setFont("AB", 8); c.drawString(L + 8, y(Tp + 14), T["polozka"]); c.drawString(kx + 8, y(Tp + 14), T["suma"])
    c.setLineWidth(0.4); c.setStrokeColor(colors.HexColor("#9A9A9A"))
    for i in range(2, RIADKOV + 1):
        c.line(L, y(Tp + rh * i), P, y(Tp + rh * i))
    c.setStrokeColor(TMAVA)
    if not prazdny:
        r = 1
        for ri in d["riadky"]:
            rr = simpleSplit(text_riadku(ri, T, bez_cien), "A", 10, kx - L - 16)
            for j, t in enumerate(rr):
                c.setFont("A", 10); c.drawString(L + 8, y(Tp + rh * (r + j) + 15), t)
            if not bez_cien:
                c.drawRightString(P - 8, y(Tp + rh * r + 15), D.suma(ri["suma"]))
            r += len(rr)

    # spodok: prevzal | zaplatené | súčty
    B, bh = Tp + rh * (RIADKOV + 1) + 18, 112
    sx, mx = P - 150, L + 190
    c.setLineWidth(1.2); c.rect(L, y(B + bh), P - L, bh)
    c.line(mx, y(B), mx, y(B + bh)); c.line(sx, y(B), sx, y(B + bh))
    c.setFont("AB", 8); c.drawString(L + 8, y(B + 14), T["prevzal"]); c.drawString(mx + 8, y(B + 14), T["zaplatene"])
    c.setFont("A", 8.5); c.setLineWidth(0.4)
    for i, t in enumerate((T["datum_kr"], T["podpis"], T["meno"])):
        yy = B + 42 + i * 26
        c.drawString(L + 8, y(yy), t); c.line(L + 95, y(yy + 2), mx - 10, y(yy + 2))
    for i, t in enumerate((T["datum_kr"], T["podpis"])):
        yy = B + 42 + i * 26
        c.drawString(mx + 8, y(yy), t); c.line(mx + 62, y(yy + 2), sx - 10, y(yy + 2))
    sh = bh / 3
    c.setLineWidth(0.8)
    c.setFillColor(SEDA); c.rect(sx + 62, y(B + bh), P - sx - 62, sh, stroke=0, fill=1); c.setFillColor(colors.black)
    c.line(sx + 62, y(B), sx + 62, y(B + bh))
    for i, t in enumerate(T["dl_sucty"]):
        if i: c.line(sx, y(B + sh * i), P, y(B + sh * i))
        c.setFont("AB", 7); c.drawString(sx + 5, y(B + sh * i + sh / 2 + 3), t)
    if not prazdny and not bez_cien:
        for i, (x, tuc) in enumerate(((d["bez_dph"], 0), (d["dph_spolu"], 0), (d["spolu"], 1))):
            c.setFont("AB" if tuc else "A", 10.5 if tuc else 9.5)
            c.drawRightString(P - 6, y(B + sh * i + sh / 2 + 4), D.suma(x))

    c.setFont("A", 7.5); c.setFillColor(colors.HexColor("#555555"))
    c.drawCentredString(W / 2, y(B + bh + 22), T["pata_dl"])
    if n.get("web"):
        c.drawCentredString(W / 2, y(B + bh + 34), n["web"])
    c.showPage(); c.save()


def zoznam(n):
    L = [f"# Zoznam dodacích listov — {n['nazov']}", "", "*Generuje `python3 _nastroje/dodaci_list.py zoznam` — ručne neupravuj.*", "",
         f"| Č. | Dátum | Odberateľ | Suma s DPH ({n.get('mena', '')}) | Stav | Faktúra |", "|---|---|---|---:|---|---|"]
    for c in vsetky_cisla():
        d = nacitaj(c); prepocitaj(d, n)
        L.append(f"| {c} | {D.datum(d['datum'])} | {d['klient']['meno']} | {'—' if d.get('bez_cien') else D.suma(d['spolu'])} | "
                 f"{d.get('stav', 'vystavený')} | {d.get('faktura') or ''} |")
    (koren() / "ZOZNAM.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def nova(n, klient=None):
    (koren() / "data").mkdir(parents=True, exist_ok=True)
    c = max(vsetky_cisla() + [0]) + 1
    k, kid = {"meno": "", "adresa": ["", ""]}, None
    if klient:
        import klienti
        k, kid = klienti.pre_doklad(KLUC, klient)
    uloz({"cislo": c, "datum": date.today().isoformat(), "vystavil": "", "klient": k, **({"klient_id": kid} if kid else {}),
          "riadky": [{"popis": "", "mnozstvo": 1, "cena": 0}], "bez_cien": False, "dodane_na": "",
          "stav": "vystavený", "faktura": None, "poznamka": ""})
    print(f"Kostra: {koren() / 'data' / f'{c}.json'}")


def na_fakturu(d, n):
    if d.get("faktura"):
        sys.exit(f"Dodací list {d['cislo']} už má faktúru {d['faktura']}.")
    if d.get("stav") != "podpísaný" and "--aj-nepodpisany" not in sys.argv:
        sys.exit("List ešte nie je podpísaný. Najprv: dodaci_list.py podpisany <č> "
                 "(alebo --aj-nepodpisany, ak človek výslovne chce faktúru bez podpisu).")
    if d.get("bez_cien"):
        print("POZOR: list je bez cien — ceny na faktúre treba doplniť.")
    import faktura as F
    F.nastav_firmu(KLUC)
    T = D.texty(n)
    extra = {"klient": d["klient"], **({"klient_id": d["klient_id"]} if d.get("klient_id") else {}),
             "datum_dodania": d["datum"],
             "riadky": [{"popis": r["popis"], "cena": r.get("cena", 0), "mnozstvo": r.get("mnozstvo", 1),
                         **({"dph": r["dph"]} if "dph" in r else {})} for r in d["riadky"]],
             "referencia": f"{T['dodaci_list'].capitalize()} {d['cislo']} ({D.datum(d['datum'])})",
             "poznamka": f"Z dodacieho listu č. {d['cislo']}."}
    cislo = F.nova(n, extra=extra)
    surove = nacitaj(d["cislo"]); surove["faktura"] = cislo; surove["stav"] = "fakturovaný"; uloz(surove)
    zoznam(n)
    print(f"→ over: python3 _nastroje/faktura.py {cislo} --kontrola  (PDF až po „áno“)")


def main():
    global KLUC
    KLUC, sys.argv[:] = firmy.vyber()
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    n = firmy.nastavenie(KLUC)
    a = sys.argv[1]
    if a == "nova":
        return nova(n, sys.argv[sys.argv.index("--klient") + 1] if "--klient" in sys.argv[:-1] else None)
    if a == "zoznam":
        zoznam(n); print("ZOZNAM.md aktualizovaný"); return
    if a == "prazdny":
        cesta = koren() / "pdf" / "Dodaci_list_prazdny.pdf"; cesta.parent.mkdir(parents=True, exist_ok=True)
        kresli({}, n, cesta, prazdny=True); print(f"PDF: {cesta}"); return
    if a == "podpisany" and len(sys.argv) > 2:
        d = nacitaj(sys.argv[2]); d["podpisany_dna"] = date.today().isoformat()
        if not d.get("faktura"):
            d["stav"] = "podpísaný"
        uloz(d); zoznam(n)
        print(f"Dodací list {d['cislo']}: podpísaný. Faktúra: dodaci_list.py {d['cislo']} --faktura"); return
    d = nacitaj(a)
    chyby = prepocitaj(d, n)
    print(f"[{n['nazov']}] Dodací list {d['cislo']} — {d['klient'].get('meno')} — {D.datum(d['datum'])}")
    for r in d.get("riadky", []):
        print(f"  {r.get('popis', '')[:45]:45} {D.suma(r.get('cena', 0)):>8} × {D.suma(r.get('mnozstvo', 1)):>5} = {D.suma(r.get('suma', 0))}")
    print(f"  Bez DPH {D.suma(d['bez_dph'])} · DPH {D.suma(d['dph_spolu'])} · SPOLU {D.suma(d['spolu'])} {n.get('mena', '')}")
    if chyby:
        print("CHYBY:"); [print("  ✗", ch) for ch in chyby]; sys.exit(2)
    T = D.texty(n)
    if sum(len(simpleSplit(text_riadku(r, T, d.get("bez_cien")), "A", 10, 400)) for r in d["riadky"]) > RIADKOV:
        sys.exit(f"Priveľa riadkov — na jeden list sa zmestí {RIADKOV}. Rozdeľ na dva listy.")
    if "--kontrola" in sys.argv:
        return
    if "--faktura" in sys.argv:
        return na_fakturu(d, n)
    cesta = koren() / "pdf" / f"Dodaci_list_{d['cislo']}.pdf"; cesta.parent.mkdir(parents=True, exist_ok=True)
    kresli(d, n, cesta); zoznam(n); print(f"PDF: {cesta}")


if __name__ == "__main__":
    main()
