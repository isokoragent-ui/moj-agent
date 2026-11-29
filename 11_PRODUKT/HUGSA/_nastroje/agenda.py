#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════════
  AGENDA — denné záznamy firmy → raporty deň / týždeň / mesiac / obdobie DPH
═══════════════════════════════════════════════════════════════════════
PREČO: človek každý deň povie (alebo nadiktuje), čo firma kúpila, predala
a urobila. Agent to zapíše a robí z toho raporty — aby bolo vidieť, ako
firma ide, čo chýba účtovníkovi a kto nezaplatil. Dane a priznania robí
ÚČTOVNÍK — toto sú podklady a prehľad, nie účtovníctvo.

JEDEN ZDROJ PRAVDY (nič sa nezapisuje dvakrát):
    výdavky, príjmy bez faktúry, aktivity → firmy/<kľúč>/agenda/zaznamy/RRRR-MM.json
    faktúry (príjem)                      → firmy/<kľúč>/faktury/data/  (číta sa odtiaľ)

POUŽITIE:
    python3 _nastroje/agenda.py den [RRRR-MM-DD]       # denný raport
    python3 _nastroje/agenda.py tyzden [RRRR-MM-DD]    # týždeň, v ktorom je dátum
    python3 _nastroje/agenda.py mesiac [RRRR-MM]       # mesačný raport (+ cieľ, rozpočet)
    python3 _nastroje/agenda.py obdobie [RRRR-MM-DD]   # obdobie DPH (dĺžka z firma.json → dph_obdobie_mesiace)
    python3 _nastroje/agenda.py prehlad                # od agenda_od po dnes
    python3 _nastroje/agenda.py kontrola [RRRR-MM]     # skontroluje záznamy mesiaca
    python3 _nastroje/agenda.py rozpocet [RRRR-MM]     # NÁVRH rozpočtu z priemeru 3 celých mesiacov
    ... --firma <kľúč>

ZÁZNAM  (zaznamy/RRRR-MM.json → {"zaznamy": [...]}):
    {"datum": "2026-11-12", "typ": "vydavok",          # vydavok / prijem / aktivita
     "suma": 49.90, "dph": 23,                         # suma VRÁTANE DPH (ako na bločku); dph v %
     "kategoria": "tovar",                             # výdavok: z firma.json → kategorie_vydavkov
     "kanal": "hotovost",                              # príjem: z firma.json → kanaly_prijmov (faktúry sem nie!)
     "druh": "stretnutie",                             # aktivita: marketing / predaj / stretnutie / ...
     "kto": "Obchod XY", "popis": "Materiál na zákazku",
     "platba": "firemna_karta",                        # z firma.json → sposoby_platby; sukromne = firma dlhuje majiteľovi
     "doklad": true,                                   # mám papierový/elektronický doklad? false = chýba účtovníkovi
     "zdroj": "diktovane",                             # alebo "blocek:OBCHOD-123" (unikátny, proti duplicitám)
     "oblast": "", "hodiny": 0,                        # nepovinné, len príjem: zárobok na hodinu podľa oblasti
     "poznamka": ""}

NEPOVINNÉ vo firma.json: "ciel_mesacne_cisty": 3000 alebo [3000, 4000] · "rozpocet_mesacne":
{"prijmy": 5000, "vydavky": {"auto": 300, ...}} (zapíše agent až po „áno“) · "oblasti": {"kluc": "Názov"} ·
"hranica_za_hodinu": 35 (zárobok na hodinu, pod ktorým sa práca neoplatí).
"""
import json, sys
from collections import defaultdict
from datetime import date, timedelta
import firmy
import faktura as F

KLUC = None
DNI = ["pondelok", "utorok", "streda", "štvrtok", "piatok", "sobota", "nedeľa"]


def koren():
    return firmy.cesty(KLUC)["agenda"]


def nast():
    return firmy.nastavenie(KLUC)


def kr(x):
    x = round(x + 0.0, 2)
    s = f"{abs(x):,.2f}".replace(",", " ").replace(".", ",")
    if s.endswith(",00"):
        s = s[:-3]
    return ("−" if x < 0 else "") + s


def dt(d):
    return f"{d.day}. {d.month}. {d.year}"


def rozdiel(teraz, predtym):
    if not predtym:
        return "—"
    p = (teraz - predtym) / abs(predtym) * 100
    return f"{'+' if p >= 0 else ''}{p:.0f} %"


def mesiace_v(od, do):
    m = date(od.year, od.month, 1)
    while m <= do:
        yield f"{m.year}-{m.month:02d}"
        m = date(m.year + (m.month == 12), m.month % 12 + 1, 1)


# ───────────── dáta
def zaznamy(od, do):
    out = []
    for m in mesiace_v(od, do):
        p = koren() / "zaznamy" / f"{m}.json"
        if p.exists():
            out += [z for z in json.loads(p.read_text(encoding="utf-8")).get("zaznamy", [])
                    if od <= date.fromisoformat(z["datum"]) <= do]
    return sorted(out, key=lambda z: z["datum"])


def faktury(od, do):
    F.nastav_firmu(KLUC)
    n = F.nacitaj_nastavenie()
    out = []
    for c in F.vsetky_cisla():
        f = F.nacitaj(c); F.prepocitaj(f, n)
        f["_d"] = date.fromisoformat(f["datum"])
        if od <= f["_d"] <= do:
            out.append(f)
    return out


def nezaplatene():
    return [f for f in faktury(date(2000, 1, 1), date(2100, 1, 1)) if f.get("stav", "vystavená") != "zaplatená"]


# ───────────── výpočty
def platca(d, n):
    od = n.get("platca_dph_od")
    return bool(od) and d >= date.fromisoformat(od)


def rozloz(z, n):
    """suma s DPH → (bez DPH, DPH); pred registráciou sa DPH nerozkladá."""
    b = float(z["suma"])
    sadzba = float(z.get("dph", 0)) if platca(date.fromisoformat(z["datum"]), n) else 0
    bez = round(b / (1 + sadzba / 100), 2)
    return bez, round(b - bez, 2)


def spocitaj(od, do, n):
    zz, ff = zaznamy(od, do), faktury(od, do)
    r = {"prijmy": defaultdict(lambda: [0.0, 0.0, 0.0, 0]), "vydavky": defaultdict(lambda: [0.0, 0.0, 0.0, 0]),
         "oblasti": defaultdict(lambda: [0.0, 0.0, 0]), "aktivity": [], "bez_dokladu": [], "sukromne": [],
         "zz": zz, "ff": ff}
    for z in zz:
        if z["typ"] == "aktivita":
            r["aktivity"].append(z); continue
        bez, dph = rozloz(z, n)
        tab = r["prijmy"] if z["typ"] == "prijem" else r["vydavky"]
        v = tab[z.get("kanal", "ine") if z["typ"] == "prijem" else z.get("kategoria", "ine")]
        v[0] += float(z["suma"]); v[1] += bez; v[2] += dph; v[3] += 1
        if z["typ"] == "prijem":
            oblast(r, z, bez)
        else:
            if not z.get("doklad"):
                r["bez_dokladu"].append(z)
            if z.get("platba") == "sukromne":
                r["sukromne"].append(z)
    for f in ff:
        v = r["prijmy"]["faktura"]
        v[0] += f["spolu"]; v[1] += f["bez_dph"]; v[2] += f["dph_spolu"]; v[3] += 1
        oblast(r, f, f["bez_dph"])
    r["prijem"] = sum(v[1] for v in r["prijmy"].values())
    r["vydavok"] = sum(v[1] for v in r["vydavky"].values())
    r["dph_von"] = sum(v[2] for v in r["prijmy"].values())
    r["dph_dnu"] = sum(v[2] for v in r["vydavky"].values())
    r["vysledok"] = r["prijem"] - r["vydavok"]
    return r


def oblast(r, z, bez):
    o = r["oblasti"][z.get("oblast") or "nezaradene"]
    o[0] += bez; o[1] += float(z.get("hodiny") or 0); o[2] += 1


def ciel(n):
    c = n.get("ciel_mesacne_cisty")
    if not c:
        return None
    return (c, c) if isinstance(c, (int, float)) else tuple(c)


# ───────────── raport
def raport(druh, od, do, pod, pdo, nazov, subor):
    n = nast()
    m = n.get("mena", "")
    r, p = spocitaj(od, do, n), spocitaj(pod, pdo, n)
    kan, kat = n.get("kanaly_prijmov", {}), n.get("kategorie_vydavkov", {})
    kan = {**kan, "faktura": "Faktúry"}
    L = [f"# {nazov}", "", f"*{n['nazov']} · {dt(od)}" + (f" – {dt(do)}" if od != do else "")
         + f" · vygenerované {dt(date.today())} · sumy v {m}*", ""]
    if druh == "prehlad":
        L += ["## Od začiatku agendy", "", "| | Spolu |", "|---|---:|",
              f"| Príjmy bez DPH | {kr(r['prijem'])} |", f"| Výdavky bez DPH | {kr(r['vydavok'])} |",
              f"| **Výsledok** | **{kr(r['vysledok'])}** |", f"| DPH na odvod (výstup − vstup) | {kr(r['dph_von'] - r['dph_dnu'])} |", ""]
        dni = (do - od).days + 1
        c = ciel(n)
        L += [f"Priemer na mesiac (30 dní): výsledok **{kr(r['vysledok'] / dni * 30)}**" + (f" · cieľ {kr(c[0])}–{kr(c[1])}" if c else "") + ".", ""]
    else:
        L += ["## Prehľad", "", "| | Toto obdobie | Predchádzajúce | Zmena |", "|---|---:|---:|---:|",
              f"| Príjmy bez DPH | {kr(r['prijem'])} | {kr(p['prijem'])} | {rozdiel(r['prijem'], p['prijem'])} |",
              f"| Výdavky bez DPH | {kr(r['vydavok'])} | {kr(p['vydavok'])} | {rozdiel(r['vydavok'], p['vydavok'])} |",
              f"| **Výsledok** | **{kr(r['vysledok'])}** | {kr(p['vysledok'])} | {rozdiel(r['vysledok'], p['vysledok'])} |",
              f"| DPH na odvod (výstup − vstup) | {kr(r['dph_von'] - r['dph_dnu'])} | {kr(p['dph_von'] - p['dph_dnu'])} | |", ""]
    if druh == "obdobie":
        L += ["*Podklad pre účtovníka — priznanie DPH robí účtovník z dokladov.*", ""]
    if druh == "mesiac":
        c = ciel(n)
        if c:
            L += [f"**Cieľ {kr(c[0])}–{kr(c[1])} čistého mesačne:** výsledok {kr(r['vysledok'])} = **{r['vysledok'] / c[0] * 100:.0f} %** dolnej hranice. "
                  "*(Výsledok pred daňami — čo si z toho majiteľ reálne vezme, rieši s účtovníkom.)*", ""]
        L += rozpocet_tabulka(r, n)

    L += ["## Príjmy podľa kanála", ""]
    if r["prijmy"]:
        L += ["| Kanál | Počet | S DPH | Bez DPH | DPH |", "|---|---:|---:|---:|---:|"]
        L += [f"| {kan.get(k, k)} | {v[3]} | {kr(v[0])} | {kr(v[1])} | {kr(v[2])} |" for k, v in sorted(r["prijmy"].items(), key=lambda x: -x[1][1])]
    else:
        L.append("*Žiadne príjmy.*")
    L.append("")

    if druh in ("mesiac", "tyzden", "prehlad") and any(k != "nezaradene" or v[1] for k, v in r["oblasti"].items()):
        nazvy, hr = n.get("oblasti", {}), n.get("hranica_za_hodinu")
        L += ["## Príjmy podľa oblasti (zárobok na hodinu)", "", "| Oblasť | Počet | Bez DPH | Hodiny | Na hodinu |" + (" vs. hranica |" if hr else ""),
              "|---|---:|---:|---:|---:|" + ("---|" if hr else "")]
        for k, (bez, hod, poc) in sorted(r["oblasti"].items(), key=lambda x: -x[1][0]):
            nh = bez / hod if hod else None
            st = ("" if nh is None else ("✅" if nh >= hr else "⚠️ pod")) if hr else ""
            L.append(f"| {nazvy.get(k, 'bez oblasti' if k == 'nezaradene' else k)} | {poc} | {kr(bez)} | {(f'{hod:g}'.replace('.', ',') if hod else '—')} | {kr(round(nh)) if nh else '—'} |" + (f" {st} |" if hr else ""))
        L.append("")

    L += ["## Výdavky podľa kategórie", ""]
    if r["vydavky"]:
        L += ["| Kategória | Počet | S DPH | Bez DPH | DPH na odpočet | Podiel |", "|---|---:|---:|---:|---:|---:|"]
        for k, v in sorted(r["vydavky"].items(), key=lambda x: -x[1][1]):
            L.append(f"| {kat.get(k, {}).get('popis', k)} | {v[3]} | {kr(v[0])} | {kr(v[1])} | {kr(v[2])} | {(v[1] / r['vydavok'] * 100 if r['vydavok'] else 0):.0f} % |")
    else:
        L.append("*Žiadne výdavky.*")
    L.append("")

    pohyby = [z for z in r["zz"] if z["typ"] != "aktivita"]
    if druh in ("mesiac", "obdobie", "prehlad"):
        vyd = sorted([z for z in pohyby if z["typ"] == "vydavok"], key=lambda z: -float(z["suma"]))[:10]
        if vyd:
            L += ["## 10 najväčších výdavkov", "", "| Dátum | Kto | Čo | Suma |", "|---|---|---|---:|"]
            L += [f"| {dt(date.fromisoformat(z['datum']))} | {z.get('kto', '')} | {z.get('popis', '')} | {kr(float(z['suma']))} |" for z in vyd]
            L.append("")
    elif pohyby or r["ff"]:
        L += ["## Pohyby", "", "| Dátum | Typ | Kto | Čo | Suma s DPH |", "|---|---|---|---|---:|"]
        for z in pohyby:
            zn = "+" if z["typ"] == "prijem" else "−"
            L.append(f"| {dt(date.fromisoformat(z['datum']))} | {'príjem' if zn == '+' else 'výdavok'} | {z.get('kto', '')} | {z.get('popis', '')} | {zn}{kr(float(z['suma']))} |")
        for f in r["ff"]:
            L.append(f"| {dt(f['_d'])} | faktúra {f['cislo']} | {f['klient']['meno']} | {f.get('stav', 'vystavená')} | +{kr(f['spolu'])} |")
        L.append("")

    L += ["## Aktivity", ""]
    L += ([f"- {dt(date.fromisoformat(a['datum']))} · **{a.get('druh', '')}** · {a.get('popis', '')}" + (f" — {a['kto']}" if a.get("kto") else "")
           for a in r["aktivity"]] or ["*Žiadne zapísané aktivity.*"])
    L.append("")

    poz = []
    if r["bez_dokladu"]:
        poz.append(f"**Výdavky bez dokladu: {len(r['bez_dokladu'])}** — bez dokladu ich účtovník neuzná: "
                   + "; ".join(f"{z['datum']} {z.get('kto', '')} {kr(float(z['suma']))}" for z in r["bez_dokladu"]))
    if r["sukromne"]:
        poz.append(f"**Zaplatené súkromne: {kr(sum(float(z['suma']) for z in r['sukromne']))}** — firma to dlhuje majiteľovi, treba preplatiť.")
    nz = nezaplatene()
    po = [f for f in nz if date.fromisoformat(f["splatnost"]) < date.today()]
    if nz:
        poz.append(f"Nezaplatené faktúry: {len(nz)} za {kr(sum(f['spolu'] for f in nz))}" + (f", **po splatnosti: {', '.join(str(f['cislo']) for f in po)}**" if po else ""))
    if druh == "mesiac" and not n.get("rozpocet_mesacne"):
        poz.append("Rozpočet nie je nastavený — po prvom celom mesiaci ho agent navrhne (`agenda.py rozpocet`).")
    L += ["## Treba riešiť", ""] + ([f"- {x}" for x in poz] or ["*Nič.*"]) + [""]

    subor.parent.mkdir(parents=True, exist_ok=True)
    subor.write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L)); print(f"\n→ {subor}")


def rozpocet_tabulka(r, n):
    rp = n.get("rozpocet_mesacne")
    if not rp:
        return []
    kat = n.get("kategorie_vydavkov", {})
    L = ["## Rozpočet vs. skutočnosť (bez DPH)", "", "| | Plán | Skutočnosť | Rozdiel |", "|---|---:|---:|---:|"]
    if rp.get("prijmy"):
        L.append(f"| **Príjmy** | {kr(rp['prijmy'])} | {kr(r['prijem'])} | {kr(r['prijem'] - rp['prijmy'])} |")
    for k, plan in sorted(rp.get("vydavky", {}).items(), key=lambda x: -x[1]):
        sk = r["vydavky"].get(k, [0, 0])[1]
        L.append(f"| {kat.get(k, {}).get('popis', k)} | {kr(plan)} | {kr(sk)} | {kr(plan - sk)}{' ⚠️' if sk > plan else ''} |")
    for k in [k for k in r["vydavky"] if k not in rp.get("vydavky", {})]:
        L.append(f"| {kat.get(k, {}).get('popis', k)} *(mimo plánu)* | 0 | {kr(r['vydavky'][k][1])} | ⚠️ |")
    pv = sum(rp.get("vydavky", {}).values())
    return L + [f"| **Výdavky spolu** | **{kr(pv)}** | **{kr(r['vydavok'])}** | **{kr(pv - r['vydavok'])}** |", ""]


def navrh_rozpoctu(mesiac):
    n = nast()
    y, m = map(int, mesiac.split("-"))
    ob = []
    for _ in range(3):
        y, m = (y - 1, 12) if m == 1 else (y, m - 1)
        od = date(y, m, 1); do = date(y + (m == 12), m % 12 + 1, 1) - timedelta(days=1)
        if n.get("agenda_od") and od >= date.fromisoformat(n["agenda_od"]):
            ob.append(spocitaj(od, do, n))
    if not ob:
        print(f"Pre {mesiac} ešte nie je ani jeden celý mesiac dát (agenda_od: {n.get('agenda_od')}) — rozpočet nenavrhnem, bolo by to tipovanie.")
        return
    k = len(ob)
    kat = defaultdict(float)
    for o in ob:
        for kl, v in o["vydavky"].items():
            kat[kl] += v[1] / k
    pr = sum(o["prijem"] for o in ob) / k
    print(f"# Návrh rozpočtu {mesiac} — {n['nazov']} (priemer {k} mes., bez DPH)\n\nPríjmy: {kr(pr)}")
    for kl, v in sorted(kat.items(), key=lambda x: -x[1]):
        print(f"  {kl:18} {kr(round(v)):>10}")
    print(f"Výdavky spolu: {kr(sum(kat.values()))} · výsledok {kr(pr - sum(kat.values()))}")
    print("\n→ Agent pridá názor a po „áno“ zapíše do firma.json → rozpocet_mesacne.")


def kontrola(mesiac):
    n = nast()
    p = koren() / "zaznamy" / f"{mesiac}.json"
    zz = json.loads(p.read_text(encoding="utf-8")).get("zaznamy", []) if p.exists() else []
    ch, zdroje = [], set()
    for i, z in enumerate(zz, 1):
        m = f"záznam {i} ({z.get('datum', '?')} {z.get('kto', '')})"
        if not str(z.get("datum", "")).startswith(mesiac):
            ch.append(f"{m}: dátum nepatrí do {mesiac}")
        t = z.get("typ")
        if t not in ("vydavok", "prijem", "aktivita"):
            ch.append(f"{m}: neznámy typ '{t}'"); continue
        if t != "aktivita":
            try:
                float(z["suma"])
            except Exception:
                ch.append(f"{m}: suma chýba alebo nie je číslo")
        if t == "vydavok":
            if z.get("kategoria") not in n.get("kategorie_vydavkov", {}):
                ch.append(f"{m}: neznáma kategória '{z.get('kategoria')}'")
            if z.get("platba") and z["platba"] not in n.get("sposoby_platby", []):
                ch.append(f"{m}: neznámy spôsob platby '{z['platba']}'")
            if "doklad" not in z:
                ch.append(f"{m}: chýba pole doklad (true/false)")
        if t == "prijem":
            if z.get("kanal") == "faktura":
                ch.append(f"{m}: faktúry sem nepatria — počítajú sa z priečinka faktury")
            elif z.get("kanal") not in n.get("kanaly_prijmov", {}):
                ch.append(f"{m}: neznámy kanál '{z.get('kanal')}'")
        zd = z.get("zdroj", "")
        if zd and zd != "diktovane":
            if zd in zdroje:
                ch.append(f"{m}: duplicita — zdroj {zd} je zapísaný dvakrát")
            zdroje.add(zd)
    print(f"{mesiac}: {len(zz)} záznamov — " + ("v poriadku" if not ch else f"{len(ch)} problémov"))
    for c in ch:
        print("  ✗", c)
    return not ch


def obdobie_rozsah(d, dlzka):
    """Obdobie DPH: 1 = mesačne, 2 = dvojmesačne (napr. Nórsko), 3 = štvrťročne."""
    m1 = d.month - (d.month - 1) % dlzka
    od = date(d.year, m1, 1)
    k = m1 + dlzka
    do = date(d.year + (k > 12), (k - 1) % 12 + 1, 1) - timedelta(days=1)
    return od, do


def main():
    global KLUC
    KLUC, sys.argv[:] = firmy.vyber()
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    druh, arg = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
    dnes = date.today()
    R = koren() / "reporty"
    if druh == "kontrola":
        sys.exit(0 if kontrola(arg or dnes.strftime("%Y-%m")) else 2)
    if druh == "rozpocet":
        return navrh_rozpoctu(arg or dnes.strftime("%Y-%m"))
    if druh == "den":
        d = date.fromisoformat(arg) if arg else dnes
        raport("den", d, d, d - timedelta(days=7), d - timedelta(days=7), f"Denný raport — {DNI[d.weekday()]} {dt(d)}", R / "den" / f"{d}.md")
    elif druh == "tyzden":
        d = date.fromisoformat(arg) if arg else dnes
        od = d - timedelta(days=d.weekday()); do = od + timedelta(days=6)
        y, w, _ = od.isocalendar()
        raport("tyzden", od, do, od - timedelta(days=7), do - timedelta(days=7), f"Týždenný raport — týždeň {w}/{y}", R / "tyzden" / f"{y}-T{w:02d}.md")
    elif druh == "mesiac":
        y, m = map(int, (arg or dnes.strftime("%Y-%m")).split("-"))
        od = date(y, m, 1); do = date(y + (m == 12), m % 12 + 1, 1) - timedelta(days=1)
        pdo = od - timedelta(days=1)
        raport("mesiac", od, do, date(pdo.year, pdo.month, 1), pdo, f"Mesačný raport — {m:02d}/{y}", R / "mesiac" / f"{y}-{m:02d}.md")
    elif druh == "obdobie":
        dl = int(nast().get("dph_obdobie_mesiace") or 1)
        d = date.fromisoformat(arg) if arg else dnes
        od, do = obdobie_rozsah(d, dl)
        pdo = od - timedelta(days=1); pod, _ = obdobie_rozsah(pdo, dl)
        raport("obdobie", od, do, pod, pdo, f"Obdobie DPH {dt(od)} – {dt(do)}", R / "obdobie" / f"{od}.md")
    elif druh == "prehlad":
        n = nast()
        if not n.get("agenda_od"):
            sys.exit("Vo firma.json chýba agenda_od (dátum, od ktorého agenda beží).")
        od = date.fromisoformat(n["agenda_od"]); do = date.fromisoformat(arg) if arg else dnes
        raport("prehlad", od, do, od, od - timedelta(days=1), f"Priebežný prehľad k {dt(do)}", R / "PREHLAD.md")
    else:
        print(__doc__); sys.exit(1)


if __name__ == "__main__":
    main()
