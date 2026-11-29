#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════════
  FAKTÚRA — z krátkeho zadania (JSON) PDF faktúra na odoslanie
═══════════════════════════════════════════════════════════════════════
PREČO: človek povie klienta, čo a za koľko — agent spraví faktúru, ktorá
vyzerá vždy rovnako, má správne súčty, DPH a splatnosť. Údaje firmy berie
z firma.json, klienta zo zoznamu klientov (klienti.py).
Faktúru POSIELA človek, nie agent — agent ju pripraví a ukáže.

POUŽITIE:
    python3 _nastroje/faktura.py nova [--klient <id>]   # kostra → faktury/data/<ďalšie č.>.json
    python3 _nastroje/faktura.py 12 --kontrola          # prepočíta a vypíše, PDF nerobí
    python3 _nastroje/faktura.py 12                     # → faktury/pdf/Faktura_12.pdf + ZOZNAM.md
    python3 _nastroje/faktura.py zaplatena 12           # označí ako zaplatenú (keď to človek potvrdí)
    python3 _nastroje/faktura.py zoznam                 # prepíše ZOZNAM.md
    ... --firma <kľúč>                                  # pri viacerých firmách

DÁTA  02_PRACA/firmy/<kľúč>/faktury/data/<číslo>.json:
    {"cislo": 12,
     "klient": {"meno": "Jana Nováková", "adresa": ["Hlavná 1", "811 01 Bratislava"]},
     "klient_id": "jana-novakova",            # nepovinné — doplní nova --klient
     "datum": "2026-11-29",                   # dátum vystavenia
     "datum_dodania": "",                     # nepovinné (v niektorých krajinách povinné — over s účtovníkom)
     "splatnost": "",                         # nepovinné → datum + splatnost_dni z firma.json
     "riadky": [{"popis": "Upratovanie kancelárie", "cena": 25, "mnozstvo": 8, "dph": 23}],
                                              # cena za kus BEZ DPH; dph v % nepovinné → dph_sadzba (ak je firma platiteľ)
     "referencia": "",                        # nepovinné — tučný riadok (projekt, objednávka)
     "stav": "vystavená",                     # vystavená / odoslaná / zaplatená
     "oblast": "", "hodiny": 0,               # nepovinné — pre raport zárobku na hodinu (agenda.py)
     "poznamka": ""}                          # len pre nás, na faktúru nejde

VZHĽAD  (firma.json → "vzhlad", všetko nepovinné — agent ho nastaví podľa fotky klientovej faktúry):
    {"farba": "#1F4D36",                      # nadpis, hlavička tabuľky, čiara pod súčtom
     "nadpis": "Faktúra – daňový doklad",     # inak podľa jazyka („Faktúra“, „Faktura“, „Invoice“)
     "platba_riadky": ["IBAN: SK…", "SWIFT: …", "Variabilný symbol: {cislo}"],   # {cislo} = číslo faktúry
     "pata_riadky": ["Zapísaná v OR OS Žilina, odd. Sro, vl. č. 123/L"],
     "poznamka_faktura": "Ďakujeme za spoluprácu."}                              # text pod súčtom
"""
import json, sys
from datetime import date, timedelta
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit
import firmy
import doklady as D

SEDA = colors.HexColor("#E7E6E6")
CERVENA = colors.HexColor("#C00000")
KLUC = None


def koren():
    return firmy.cesty(KLUC)["faktury"]


def nastav_firmu(kluc):
    global KLUC
    KLUC = kluc


def nacitaj_nastavenie():
    return firmy.nastavenie(KLUC)


def nacitaj(cislo):
    return json.loads((koren() / "data" / f"{int(cislo)}.json").read_text(encoding="utf-8"))


def uloz(f):
    surove = {k: v for k, v in f.items() if k not in ("bez_dph", "dph_spolu", "spolu")}
    for r in surove.get("riadky", []):
        r.pop("suma", None)
    (koren() / "data" / f"{int(f['cislo'])}.json").write_text(
        json.dumps(surove, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def vsetky_cisla():
    d = koren() / "data"
    return sorted(int(p.stem) for p in d.glob("*.json") if p.stem.isdigit()) if d.exists() else []


def prepocitaj(f, n):
    chyby = []
    if not f.get("klient", {}).get("meno"):
        chyby.append("chýba meno klienta (klient.meno)")
    try:
        dv = date.fromisoformat(f["datum"])
    except Exception:
        chyby.append("datum chýba alebo nie je RRRR-MM-DD"); dv = None
    if not f.get("splatnost") and dv:
        f["splatnost"] = (dv + timedelta(days=int(n.get("splatnost_dni", 14)))).isoformat()
    if f.get("splatnost") and dv and date.fromisoformat(f["splatnost"]) < dv:
        chyby.append("splatnosť je pred dátumom vystavenia")
    if not f.get("riadky"):
        chyby.append("faktúra nemá žiadne riadky")
    f["bez_dph"], f["dph_spolu"], f["spolu"] = D.prepocitaj_riadky(f.get("riadky", []), f.get("datum", ""), n, chyby)
    if not n.get("ucet"):
        chyby.append("vo firma.json chýba účet (ucet)")
    return chyby


def svetla(farba, podiel=0.85):
    """Svetlý odtieň farby (pozadie hlavičky tabuľky)."""
    return colors.Color(farba.red + (1 - farba.red) * podiel, farba.green + (1 - farba.green) * podiel,
                        farba.blue + (1 - farba.blue) * podiel)


def kresli(f, n, cesta):
    T = D.texty(n)
    V = n.get("vzhlad") or {}
    FARBA = colors.HexColor(V["farba"]) if V.get("farba") else colors.black
    POZADIE = svetla(FARBA) if V.get("farba") else SEDA
    nadpis = V.get("nadpis") or T["faktura"]
    mena = n.get("mena", "")
    dph_ano = D.platca_dph(f["datum"], n)
    W, H = A4
    c = canvas.Canvas(str(cesta), pagesize=A4)
    c.setTitle(f"{nadpis} {f['cislo']}"); c.setAuthor(n["nazov"])
    y = lambda top: H - top
    L, P, R = 35, 560, 325

    # hlavička: logo (alebo názov) vľavo, nadpis a dodávateľ vpravo
    logo = firmy.cesty(KLUC)["logo"]
    if logo.exists():
        c.drawImage(str(logo), L + 10, y(95), width=220, height=50, preserveAspectRatio=True, anchor="w", mask="auto")
    c.setFillColor(FARBA); c.setFont("AB", 18 if len(nadpis) < 16 else 14)
    c.drawRightString(P, y(37), f"{nadpis}   {f['cislo']}"); c.setFillColor(colors.black)
    c.setStrokeColor(FARBA); c.setLineWidth(0.8); c.line(R, y(46), P, y(46)); c.setStrokeColor(colors.black)
    c.setFont("AB", 11); c.drawString(R, y(61), n["nazov"])
    c.setFont("A", 9.5)
    for i, r in enumerate(D.hlavicka_firmy(n)):
        c.drawString(R, y(75 + i * 13), r)

    # klient
    k = f["klient"]
    c.setFont("AB", 7.5); c.drawString(L + 10, y(128), T["odberatel"])
    c.setFont("AB", 10.5); c.drawString(L + 10, y(144), k["meno"])
    c.setFont("A", 10)
    for i, r in enumerate(k.get("adresa", [])):
        c.drawString(L + 10, y(159 + i * 14), r)

    # dátumy
    riadky_d = [(T["datum_vystavenia"], D.datum(f["datum"]), False)]
    if f.get("datum_dodania"):
        riadky_d.append((T["datum_dodania"], D.datum(f["datum_dodania"]), False))
    riadky_d.append((T["splatnost"], D.datum(f["splatnost"]), True))
    for i, (t, h, cerv) in enumerate(riadky_d):
        yy = 150 + i * 19
        c.setFont("A", 10.5); c.drawString(R + 10, y(yy), t)
        c.setFont("AB" if cerv else "A", 10.5)
        if cerv: c.setFillColor(CERVENA)
        c.drawString(R + 115, y(yy), h); c.setFillColor(colors.black)
    if f.get("referencia"):
        c.setFont("AB", 9); c.drawString(R + 10, y(150 + len(riadky_d) * 19 + 6), f["referencia"])

    # tabuľka
    stl = {"cena": 352, "mnozstvo": 405, "dph": 455, "suma": 522}
    top = 245
    c.setFillColor(POZADIE); c.rect(L - 5, y(top + 15), P - L + 5, 15, stroke=0, fill=1)
    c.setFillColor(colors.black); c.setFont("AB", 7.5)
    c.drawString(L + 10, y(top + 10.5), T["popis"])
    for kl in ("cena", "mnozstvo", "dph", "suma"):
        c.drawCentredString(stl[kl], y(top + 10.5), T[kl])
    ry = top + 27
    for r in f["riadky"]:
        rr = simpleSplit(r["popis"], "A", 9, 280)
        c.setFont("A", 9)
        for j, t in enumerate(rr):
            c.drawString(L + 10, y(ry + j * 11), t)
        c.drawCentredString(stl["cena"], y(ry), D.suma(r.get("cena", 0)))
        c.drawCentredString(stl["mnozstvo"], y(ry), D.suma(r.get("mnozstvo", 1)))
        c.drawCentredString(stl["dph"], y(ry), (D.suma(r["dph"]) + " %") if dph_ano else "—")
        c.drawCentredString(stl["suma"], y(ry), D.suma(r["suma"]))
        ry += 11 * len(rr) + 6
    c.setFillColor(POZADIE); c.rect(L - 5, y(ry + 1), P - L + 5, 4, stroke=0, fill=1); c.setFillColor(colors.black)

    # súčty
    s = ry + 20
    c.setFont("AB", 10.5)
    if dph_ano:
        c.drawString(R, y(s), T["bez_dph"]); c.drawRightString(P - 10, y(s), f"{D.suma(f['bez_dph'])} {mena}")
        c.drawString(R, y(s + 19), T["dph_spolu"]); c.drawRightString(P - 10, y(s + 19), f"{D.suma(f['dph_spolu'])} {mena}")
        s += 19
    c.setStrokeColor(FARBA); c.setLineWidth(0.8); c.line(R, y(s + 8), P, y(s + 8)); c.setStrokeColor(colors.black)
    c.setFont("AB", 13.5)
    c.drawString(R, y(s + 26), T["na_uhradu"]); c.drawRightString(P - 10, y(s + 26), f"{D.suma(f['spolu'])} {mena}")
    if not dph_ano:
        c.setFont("A", 8.5); c.drawString(R, y(s + 42), T["neplatca"])
    if V.get("poznamka_faktura"):
        c.setFont("A", 9)
        for i, t in enumerate(simpleSplit(V["poznamka_faktura"], "A", 9, P - R)):
            c.drawString(R, y(s + 58 + i * 11), t)

    # platba
    p = max(s + 85, 420)
    c.setFont("AB", 10.5)
    c.drawString(L, y(p), T["pokyn"])
    c.drawString(L, y(p + 20), f"{T['ucet']}  {n['ucet']}")
    c.setFont("A", 9)
    for i, t in enumerate(([n["banka"]] if n.get("banka") else []) + [r.replace("{cislo}", str(f["cislo"])) for r in V.get("platba_riadky", [])]):
        c.drawString(L, y(p + 36 + i * 12), t)

    # pätička
    c.setFont("A", 8.5); c.setFillColor(colors.HexColor("#444444"))
    pata = "  ·  ".join(x for x in [n["nazov"]] + [r for r in n.get("identifikacia", []) if r and not r.rstrip().endswith(":")] if x)
    kontakt = "  ·  ".join(x for x in [f"{T['tel']} {n['telefon']}" if n.get("telefon") else "", n.get("email", ""), n.get("web", "")] if x)
    riadky_paty = [pata] + ([kontakt] if kontakt else []) + list(V.get("pata_riadky", []))
    for i, t in enumerate(riadky_paty):
        c.drawCentredString(W / 2, y(807 - (len(riadky_paty) - 1 - i) * 12), t)
    c.showPage(); c.save()


def zoznam(n):
    mena = n.get("mena", "")
    L = [f"# Zoznam faktúr — {n['nazov']}", "", "*Generuje `python3 _nastroje/faktura.py zoznam` — ručne neupravuj.*", "",
         f"| Č. | Dátum | Splatné | Klient | Suma ({mena}) | Stav |", "|---|---|---|---|---:|---|"]
    for c in vsetky_cisla():
        f = nacitaj(c); prepocitaj(f, n)
        L.append(f"| {c} | {D.datum(f['datum'])} | {D.datum(f['splatnost'])} | {f['klient']['meno']} | {D.suma(f['spolu'])} | {f.get('stav', 'vystavená')} |")
    (koren() / "ZOZNAM.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def nova(n, klient=None, extra=None):
    (koren() / "data").mkdir(parents=True, exist_ok=True)
    c = max(vsetky_cisla() + [int(n.get("posledne_cislo_faktury") or 0)]) + 1
    k, kid = {"meno": "", "adresa": ["", ""]}, None
    if klient:
        import klienti
        k, kid = klienti.pre_doklad(KLUC, klient)
    f = {"cislo": c, "klient": k, **({"klient_id": kid} if kid else {}), "datum": date.today().isoformat(),
         "datum_dodania": "", "splatnost": "",
         "riadky": [{"popis": "", "cena": 0, "mnozstvo": 1}], "referencia": "", "stav": "vystavená", "poznamka": ""}
    f.update(extra or {})
    uloz(f)
    print(f"Kostra: {koren() / 'data' / f'{c}.json'}")
    return c


def main():
    kluc, sys.argv[:] = firmy.vyber()
    nastav_firmu(kluc)
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    n = nacitaj_nastavenie()
    a = sys.argv[1]
    if a == "nova":
        return nova(n, sys.argv[sys.argv.index("--klient") + 1] if "--klient" in sys.argv[:-1] else None)
    if a == "zoznam":
        zoznam(n); print("ZOZNAM.md aktualizovaný"); return
    if a == "zaplatena" and len(sys.argv) > 2:
        f = nacitaj(sys.argv[2]); f["stav"] = "zaplatená"; f["zaplatena_dna"] = date.today().isoformat()
        uloz(f); zoznam(n); print(f"Faktúra {f['cislo']} označená ako zaplatená."); return
    f = nacitaj(a)
    chyby = prepocitaj(f, n)
    print(f"[{n['nazov']}] Faktúra {f['cislo']} — {f['klient'].get('meno')} — {D.datum(f['datum'])} → splatné {D.datum(f['splatnost'])}")
    for r in f.get("riadky", []):
        print(f"  {r.get('popis', '')[:45]:45} {D.suma(r.get('cena', 0)):>8} × {D.suma(r.get('mnozstvo', 1)):>5}  dph {D.suma(r.get('dph', 0))}%  = {D.suma(r.get('suma', 0))}")
    print(f"  Bez DPH {D.suma(f['bez_dph'])} · DPH {D.suma(f['dph_spolu'])} · NA ÚHRADU {D.suma(f['spolu'])} {n.get('mena', '')}")
    if chyby:
        print("CHYBY:"); [print("  ✗", ch) for ch in chyby]; sys.exit(2)
    if "--kontrola" in sys.argv:
        return
    cesta = koren() / "pdf" / f"Faktura_{f['cislo']}.pdf"
    cesta.parent.mkdir(parents=True, exist_ok=True)
    kresli(f, n, cesta); zoznam(n)
    print(f"PDF: {cesta}\n→ Ukáž faktúru človeku. Odosiela ju ON, nie agent.")


if __name__ == "__main__":
    main()
