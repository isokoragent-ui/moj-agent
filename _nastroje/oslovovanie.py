#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════════
  OSLOVOVANIE FIRIEM — zoznamy podľa odvetví, denná dávka, upratovanie
═══════════════════════════════════════════════════════════════════════
PREČO: B2B e-maily (sklenárstva, tréningové centrá, upratovacie firmy,
Airbnb…) — každé odvetvie vo vlastnom priečinku, nič sa nemieša.
Kto sa neozve, vypadne zo zoznamu do archívu a už ho znova neoslovíme.
Postup a pravidlá → 02_PRACA/oslovovanie/README.md

NIČ NEODOSIELA. Dávka je len návrh pre Luka; odosiela hlavné okno cez
Gmail (salg@) až po „áno“.

    python3 _nastroje/oslovovanie.py prehlad
    python3 _nastroje/oslovovanie.py zber sklenarstva [--max 40] [--aj-bez-emailu] [--aj-enk]
    python3 _nastroje/oslovovanie.py doplnit <orgnr> <email> [zdroj-URL] [--meno "Meno, rola"]
    python3 _nastroje/oslovovanie.py davka [--pocet 15] [--datum 2026-12-21]
    python3 _nastroje/oslovovanie.py odoslane <orgnr> [<orgnr> …] [--datum D]
    python3 _nastroje/oslovovanie.py odpoved <orgnr> zaujem|nezaujem|odhlaseny|bounce [poznámka]
    python3 _nastroje/oslovovanie.py upratat [--datum D]

STAVY v kontakty.csv:
  doplnit (firma sedí, chýba e-mail — doplní hľadač z webu alebo Luk) → novy → e1 (prvý e-mail odišiel) → e2 (pripomienka odišla)
  → odpoveď: zaujem (ostáva v zozname, rieši sa ručne)
  → archív (ODOSLANE.csv): bez_odpovede · nezaujem · odhlaseny · bounce
"""
import csv, json, sys, urllib.request, urllib.parse
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "_nastroje"))
from sameie_agder import KOMUNY  # Agder obce + priorita vzdialenosti (KÓD #1: jeden zdroj)

PRIEC = ROOT / "02_PRACA" / "oslovovanie"
ODV = PRIEC / "odvetvia"
ARCHIV = PRIEC / "ODOSLANE.csv"
NAST = PRIEC / "nastavenie.json"
DAVKY = PRIEC / "davky"

POLIA = ["orgnr", "navn", "forma", "kommune", "priorita", "epost", "telefon", "web",
         "naeringskode", "aktivitet", "stav", "pridane", "e1", "e2", "odpoved", "poznamka", "zdroj"]
POLIA_ARCH = ["orgnr", "navn", "epost_domena", "odvetvie", "stav", "e1", "e2", "uzavrete"]
UZAVRETE = {"bez_odpovede", "nezaujem", "odhlaseny", "bounce"}
SUKROMNE = ("@gmail.", "@hotmail.", "@outlook.", "@live.", "@yahoo.", "@icloud.", "@online.no", "@me.com")
FORMY_OK = ["AS", "ASA", "ANS", "DA", "NUF", "SA"]   # firmy; ENK = fyzická osoba, FLI/STI = spolky a nadácie


VSEOBECNE = ("post", "firmapost", "info", "kontakt", "mail", "booking", "resepsjon", "kundeservice",
             "salg", "admin", "kontor", "office", "service", "ordre", "faktura", "hei", "hello")


def osobna_adresa(mail):
    """meno@firma.no — adresát je fyzická osoba (pozor na § 15); post@/info@ = firma."""
    return mail.split("@")[0].lower() not in VSEOBECNE


def sukromny(mail):
    return any(k in mail.lower() for k in SUKROMNE)


# ─── pomocné ─────────────────────────────────────────────────────────
def nast():
    return json.loads(NAST.read_text(encoding="utf-8"))


def dnes(argv):
    if "--datum" in argv:
        return date.fromisoformat(argv[argv.index("--datum") + 1])
    return date.today()


def prac_dni(od, do):
    """Počet pracovných dní (po–pi) medzi dvoma dátumami."""
    n, d = 0, od
    while d < do:
        d += timedelta(days=1)
        if d.weekday() < 5:
            n += 1
    return n


def odvetvia():
    return sorted(p.name for p in ODV.iterdir() if (p / "odvetvie.json").exists())


def cfg(odv):
    return json.loads((ODV / odv / "odvetvie.json").read_text(encoding="utf-8"))


def citaj(odv):
    f = ODV / odv / "kontakty.csv"
    if not f.exists():
        return []
    with f.open(encoding="utf-8") as h:
        return list(csv.DictReader(h))


def zapis(odv, riadky):
    f = ODV / odv / "kontakty.csv"
    with f.open("w", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, fieldnames=POLIA)
        w.writeheader()
        for r in riadky:
            w.writerow({k: r.get(k, "") for k in POLIA})


def archiv():
    if not ARCHIV.exists():
        return []
    with ARCHIV.open(encoding="utf-8") as h:
        return list(csv.DictReader(h))


def do_archivu(odv, r, stav, kedy):
    nove = not ARCHIV.exists()
    with ARCHIV.open("a", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, fieldnames=POLIA_ARCH)
        if nove:
            w.writeheader()
        dom = r.get("epost", "").split("@")[-1]
        # Minimalizácia údajov: v archíve len firma, doména a dátumy — nie celá adresa.
        w.writerow({"orgnr": r["orgnr"], "navn": r["navn"], "epost_domena": dom, "odvetvie": odv,
                    "stav": stav, "e1": r.get("e1", ""), "e2": r.get("e2", ""), "uzavrete": kedy.isoformat()})


def vsetky_znamy():
    """orgnr a domény, ktoré už sú v niektorom zozname alebo v archíve — nikdy dvakrát."""
    org, dom = set(), set()
    for a in archiv():
        org.add(a["orgnr"]); dom.add(a["epost_domena"].lower())
    for o in odvetvia():
        for r in citaj(o):
            org.add(r["orgnr"])
            if r.get("epost") and not sukromny(r["epost"]):
                dom.add(r["epost"].split("@")[-1].lower())
    return org, dom


def najdi(orgnr):
    for o in odvetvia():
        riadky = citaj(o)
        for r in riadky:
            if r["orgnr"] == orgnr:
                return o, riadky, r
    sys.exit(f"orgnr {orgnr} nie je v žiadnom zozname")


def limit_dna(kedy):
    n = nast()
    start = date.fromisoformat(n["start_odosielania"])
    tyzden = max(0, (kedy - start).days // 7)
    plan = n["zahrievanie_denne"]
    return plan[min(tyzden, len(plan) - 1)]


# ─── príkazy ─────────────────────────────────────────────────────────
def brreg(kody, kommuner, stranka):
    q = {"naeringskode": ",".join(kody), "kommunenummer": ",".join(kommuner),
         "size": "200", "page": str(stranka)}
    url = "https://data.brreg.no/enhetsregisteret/api/enheter?" + urllib.parse.urlencode(q)
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)


def zber(argv):
    odv = argv[0]
    c = cfg(odv)
    mx = int(argv[argv.index("--max") + 1]) if "--max" in argv else 50
    aj_enk = "--aj-enk" in argv
    bez_mailu = "--aj-bez-emailu" in argv
    formy = c.get("formy", FORMY_OK) + (["ENK"] if aj_enk else [])
    kommuner = [k for k, (_, p) in KOMUNY.items() if p <= c.get("max_priorita_obce", 3)]
    slova = [s.lower() for s in c.get("slova_v_nazve_alebo_aktivite", [])]
    vylucit = [s.lower() for s in c.get("vylucit_slova", [])]
    org, dom = vsetky_znamy()
    riadky = citaj(odv)
    pridane, preskocene = 0, {"bez_emailu": 0, "enk": 0, "uz_zname": 0, "mimo_odvetvia": 0, "zanikla": 0, "sukromny_email": 0, "ina_forma": 0}
    stranka = 0
    while pridane < mx:
        d = brreg(c["naeringskody"], kommuner, stranka)
        for e in d.get("_embedded", {}).get("enheter", []):
            if pridane >= mx:
                break
            mail = (e.get("epostadresse") or "").strip()
            forma = e.get("organisasjonsform", {}).get("kode", "")
            text = (e["navn"] + " " + " ".join(e.get("aktivitet", []))).lower()
            if e.get("konkurs") or e.get("underAvvikling") or e.get("underTvangsavviklingEllerTvangsopplosning"):
                preskocene["zanikla"] += 1; continue
            if forma not in formy:
                preskocene["enk" if forma == "ENK" else "ina_forma"] += 1; continue  # ENK = fyzická osoba → § 15
            if not mail and not bez_mailu:
                preskocene["bez_emailu"] += 1; continue
            if sukromny(mail) and not aj_enk:
                preskocene["sukromny_email"] += 1; continue
            if slova and not any(s in text for s in slova):
                preskocene["mimo_odvetvia"] += 1; continue
            if any(s in text for s in vylucit):
                preskocene["mimo_odvetvia"] += 1; continue
            d_mail = mail.split("@")[-1].lower() if mail else ""
            if e["organisasjonsnummer"] in org or (d_mail and d_mail in dom):
                preskocene["uz_zname"] += 1; continue
            adr = e.get("forretningsadresse") or e.get("postadresse") or {}
            komnr = adr.get("kommunenummer", "")
            riadky.append({
                "orgnr": e["organisasjonsnummer"], "navn": e["navn"], "forma": forma,
                "kommune": KOMUNY.get(komnr, (adr.get("kommune", ""), 9))[0],
                "priorita": KOMUNY.get(komnr, ("", 9))[1], "epost": mail,
                "telefon": e.get("mobil") or e.get("telefon") or "", "web": e.get("hjemmeside", ""),
                "naeringskode": e.get("naeringskode1", {}).get("kode", ""),
                "aktivitet": " ".join(e.get("aktivitet", []))[:200],
                "stav": "novy" if mail else "doplnit", "pridane": date.today().isoformat(),
                "zdroj": "brreg" if mail else "",
            })
            org.add(e["organisasjonsnummer"])
            if d_mail:
                dom.add(d_mail)
            pridane += 1
        stranka += 1
        if stranka >= d.get("page", {}).get("totalPages", 0):
            break
    riadky.sort(key=lambda r: (r["stav"] != "novy", int(r.get("priorita") or 9), r["navn"]))
    zapis(odv, riadky)
    print(f"{odv}: pridaných {pridane} · spolu v zozname {len(riadky)}")
    print("preskočené:", ", ".join(f"{k} {v}" for k, v in preskocene.items() if v))


def vypln(text, r):
    return (text.replace("{firma}", r["navn"].title().replace(" As", " AS"))
                .replace("{kommune}", r["kommune"].title()))


def sablona(odv):
    t = (ODV / odv / "SABLONA.md").read_text(encoding="utf-8")
    casti = {}
    for kus in t.split("\n## ")[1:]:
        nazov, _, telo = kus.partition("\n")
        casti[nazov.strip().split()[0]] = telo.strip()
    return casti


def davka(argv):
    kedy = dnes(argv)
    n = nast()
    limit = int(argv[argv.index("--pocet") + 1]) if "--pocet" in argv else limit_dna(kedy)
    vyber = []
    # 1) pripomienky, ktoré sú na rade (E1 pred ≥ N pracovnými dňami, bez odpovede)
    for o in odvetvia():
        for r in citaj(o):
            if r["stav"] == "e1" and prac_dni(date.fromisoformat(r["e1"]), kedy) >= n["pripomienka_po_prac_dnoch"]:
                vyber.append((o, r, "E2"))
    # 2) noví — striedavo z odvetví, ktoré sú zapnuté, najbližšie obce najprv
    rady = {o: [r for r in citaj(o) if r["stav"] == "novy"] for o in odvetvia() if cfg(o).get("aktivne", True)}
    while len(vyber) < limit and any(rady.values()):
        for o in list(rady):
            if rady[o] and len(vyber) < limit:
                vyber.append((o, rady[o].pop(0), "E1"))
    vyber = vyber[:max(limit, sum(1 for v in vyber if v[2] == "E2"))]
    DAVKY.mkdir(exist_ok=True)
    f = DAVKY / f"{kedy.isoformat()}.md"
    out = [f"# Dávka {kedy.isoformat()} — {len(vyber)} e-mailov (limit dňa {limit})",
           "", "Na schválenie Lukovi. Po „áno“ odošle hlavné okno cez Gmail (salg@), potom",
           "`python3 _nastroje/oslovovanie.py odoslane <orgnr…>`.", ""]
    for i, (o, r, typ) in enumerate(vyber, 1):
        s = sablona(o)
        predmet = vypln(s.get(f"{typ}-predmet", ""), r)
        telo = vypln(s.get(typ, ""), r)
        out += [f"---", f"## {i}. [{o}] {r['navn']} · {r['kommune']} · {typ}",
                f"Komu: {r['epost']}" + (" (osobná pracovná adresa)" if osobna_adresa(r['epost']) else "") + f" · orgnr {r['orgnr']}" + (f" · web {r['web']}" if r['web'] else "") + (f" · zdroj {r.get('zdroj')}" if r.get('zdroj') else ""),
                f"Predmet: {predmet}", "", telo, ""]
    f.write_text("\n".join(out), encoding="utf-8")
    e2 = sum(1 for v in vyber if v[2] == "E2")
    print(f"Dávka {kedy}: {len(vyber)} (nové {len(vyber) - e2}, pripomienky {e2}) → {f.relative_to(ROOT)}")


def odoslane(argv):
    kedy = dnes(argv)
    for orgnr in [a for a in argv if a.isdigit() and len(a) == 9]:
        o, riadky, r = najdi(orgnr)
        if r["stav"] == "novy":
            r["stav"], r["e1"] = "e1", kedy.isoformat()
        elif r["stav"] == "e1":
            r["stav"], r["e2"] = "e2", kedy.isoformat()
        else:
            print(f"{orgnr}: stav {r['stav']} — nemením"); continue
        zapis(o, riadky)
        print(f"{orgnr} {r['navn']}: → {r['stav']}")


def doplnit(argv):
    orgnr, mail = argv[0], argv[1].strip().lower()
    if sukromny(mail):
        sys.exit(f"{mail}: súkromná schránka (gmail, hotmail…) — nepridávam, § 15")
    meno = argv[argv.index("--meno") + 1] if "--meno" in argv else ""
    zdroj = next((a for a in argv[2:] if a.startswith("http")), "")
    o, riadky, r = najdi(orgnr)
    r["epost"] = mail
    r["zdroj"] = zdroj or r.get("zdroj", "")
    if meno:
        r["poznamka"] = (r.get("poznamka", "") + f" kontakt: {meno}").strip()
    if r["stav"] == "doplnit":
        r["stav"] = "novy"
    zapis(o, riadky)
    print(f"{r['navn']}: e-mail {mail} → {r['stav']}")


def odpoved(argv):
    orgnr, stav = argv[0], argv[1]
    pozn = " ".join(a for a in argv[2:] if not a.startswith("--"))
    o, riadky, r = najdi(orgnr)
    r["odpoved"] = date.today().isoformat()
    r["poznamka"] = (r.get("poznamka", "") + " " + pozn).strip()
    if stav == "zaujem":
        r["stav"] = "zaujem"
        zapis(o, riadky)
        print(f"{r['navn']}: ZÁUJEM — ostáva v zozname, pridaj do 02_PRACA/LUDIA.md / klienti")
        return
    if stav not in UZAVRETE:
        sys.exit(f"stav musí byť zaujem alebo {', '.join(sorted(UZAVRETE))}")
    do_archivu(o, r, stav, date.today())
    zapis(o, [x for x in riadky if x["orgnr"] != orgnr])
    print(f"{r['navn']}: {stav} → archív (už ho neoslovíme)")


def upratat(argv):
    kedy = dnes(argv)
    dni = nast()["bez_odpovede_po_prac_dnoch"]
    spolu = 0
    for o in odvetvia():
        riadky, ostava = citaj(o), []
        for r in riadky:
            if r["stav"] == "e2" and prac_dni(date.fromisoformat(r["e2"]), kedy) >= dni:
                do_archivu(o, r, "bez_odpovede", kedy); spolu += 1
                print(f"  [{o}] {r['navn']} → bez_odpovede")
            else:
                ostava.append(r)
        zapis(o, ostava)
    print(f"Upratané: {spolu} do archívu.")


def prehlad(argv):
    kedy = dnes(argv)
    print(f"Dnes {kedy} · limit dňa {limit_dna(kedy)} (zahrievanie od {nast()['start_odosielania']})")
    print(f"{'odvetvie':24} {'doplnit':>7} {'novy':>5} {'e1':>4} {'e2':>4} {'zaujem':>7}  aktívne")
    for o in odvetvia():
        rs = citaj(o)
        p = lambda s: sum(1 for r in rs if r["stav"] == s)
        print(f"{o:24} {p('doplnit'):>7} {p('novy'):>5} {p('e1'):>4} {p('e2'):>4} {p('zaujem'):>7}  {'áno' if cfg(o).get('aktivne', True) else 'nie'}")
    a = archiv()
    if a:
        from collections import Counter
        print("archív:", dict(Counter(x["stav"] for x in a)))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    prikaz, argv = sys.argv[1], sys.argv[2:]
    {"zber": zber, "davka": davka, "odoslane": odoslane, "odpoved": odpoved,
     "upratat": upratat, "prehlad": prehlad, "doplnit": doplnit}.get(prikaz, lambda a: sys.exit(__doc__))(argv)
