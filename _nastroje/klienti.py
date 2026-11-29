#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════════
  KLIENTI — jeden zoznam klientov na firmu; faktúry a dodacie listy z neho berú údaje
═══════════════════════════════════════════════════════════════════════
PREČO: meno a adresa klienta sa písali do každej faktúry a dodacieho listu zvlášť
→ preklepy, rôzne adresy, nevieme povedať „koľko nám kto dlží“. Teraz: klient sa
zapíše raz, doklady naň odkazujú (klient_id) a história sa dá vytiahnuť jedným príkazom.
Všeobecné pre ľubovoľnú firmu (cesty v firmy.py) → pôjde do produktu HUGSA.

POUŽITIE:
    python3 _nastroje/klienti.py zoznam                      # prehľad + prepíše ZOZNAM_<firma>.md
    python3 _nastroje/klienti.py ukaz esso-vegarshei         # karta klienta + história
    python3 _nastroje/klienti.py hladaj esso                 # hľadá v id, mene, adrese, kontakte
    python3 _nastroje/klienti.py pridaj "Esso Vegårshei" --adresa "Heiveien 871" --adresa "4985 Vegårshei" \\
            [--id esso-vegarshei] [--orgnr ...] [--kontakt ...] [--epost ...] [--telefon ...] \\
            [--typ firma|sukromna|obec] [--poznamka ...]
    python3 _nastroje/klienti.py uprav esso-vegarshei --telefon "..."   # zmení len uvedené polia
    python3 _nastroje/klienti.py import                      # naplní zoznam z existujúcich faktúr a dodacích listov
    ... --firma zivnost                                      # bez prepínača = AS

    Na dokladoch:  faktura.py nova --klient esso-vegarshei
                   folgeseddel.py nova --klient esso-vegarshei
    Doklad si uloží kópiu mena a adresy (platí stav v deň vystavenia) + klient_id.

DÁTA  <firma>/klienti.json:  {"klienti": [{"id", "navn", "adresse": [...], "orgnr", "kontakt",
                                           "epost", "telefon", "typ", "poznamka", "od"}]}
"""
import json, re, sys, unicodedata
from datetime import date
import firmy

POLIA = ["orgnr", "kontakt", "epost", "telefon", "typ", "poznamka"]


def cesta(kluc):
    return firmy.FIRMY[kluc]["klienti"]


def nacitaj(kluc):
    p = cesta(kluc)
    if not p.exists():
        return {"klienti": []}
    return json.loads(p.read_text(encoding="utf-8"))


def uloz(kluc, d):
    p = cesta(kluc)
    p.parent.mkdir(parents=True, exist_ok=True)
    d["klienti"].sort(key=lambda k: k["navn"].lower())
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def slug(text):
    t = text.lower().replace("ø", "o").replace("æ", "ae").replace("å", "a")
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def najdi(kluc, co):
    """Presné id, inak jediná zhoda v mene. Pri nejednoznačnosti koniec s ponukou."""
    kl = nacitaj(kluc)["klienti"]
    for k in kl:
        if k["id"] == co:
            return k
    zhody = [k for k in kl if co.lower() in k["navn"].lower() or co.lower() in k["id"]]
    if len(zhody) == 1:
        return zhody[0]
    if not zhody:
        sys.exit(f"Klient „{co}“ nie je v zozname ({cesta(kluc)}). Pridaj: klienti.py pridaj \"Meno\" --adresa ...")
    sys.exit(f"„{co}“ sedí na viac klientov: " + ", ".join(k["id"] for k in zhody))


def pre_doklad(kluc, co):
    """Údaje na faktúru / dodací list: (kunde-dict, klient_id)."""
    k = najdi(kluc, co)
    return {"navn": k["navn"], "adresse": list(k.get("adresse", []))}, k["id"]


def argumenty(argv):
    """--pole hodnota; --adresa sa môže opakovať."""
    a, i = {"adresa": []}, 0
    zvysok = []
    while i < len(argv):
        x = argv[i]
        if x.startswith("--") and i + 1 < len(argv):
            pole = x[2:]
            if pole == "adresa":
                a["adresa"].append(argv[i + 1])
            else:
                a[pole] = argv[i + 1]
            i += 2
        else:
            zvysok.append(x); i += 1
    return a, zvysok


def pridaj(kluc, navn, a, ticho=False):
    d = nacitaj(kluc)
    kid = a.get("id") or slug(navn)
    if any(k["id"] == kid for k in d["klienti"]):
        sys.exit(f"Klient s id „{kid}“ už existuje — použi: klienti.py uprav {kid} ...")
    k = {"id": kid, "navn": navn, "adresse": a.get("adresa", [])}
    for p in POLIA:
        k[p] = a.get(p, "")
    k["od"] = a.get("od", date.today().isoformat())
    d["klienti"].append(k); uloz(kluc, d)
    if not ticho:
        print(f"Pridaný: {kid} — {navn}")
    return k


def uprav(kluc, co, a):
    d = nacitaj(kluc)
    kid = najdi(kluc, co)["id"]
    k = next(x for x in d["klienti"] if x["id"] == kid)
    if a.get("adresa"):
        k["adresse"] = a["adresa"]
    for p in POLIA + ["navn"]:
        if p in a:
            k[p] = a[p]
    uloz(kluc, d); print(f"Upravený: {kid}")


# ─ doklady klienta (faktúry + dodacie listy tej istej firmy)
def doklady(kluc):
    """Zoznam (typ, číslo, dátum, kunde-dict, klient_id, suma, stav)."""
    import faktura as F
    out = []
    F.nastav_firmu(kluc)
    nast = F.nacitaj_nastavenie()
    for n in F.vsetky_cisla():
        f = F.nacitaj(n); F.prepocitaj(f, nast)
        out.append(("faktúra", n, f["fakturadato"], f["kunde"], f.get("klient_id"), f["spolu"],
                     f.get("stav", "vystavená"), f.get("forfallsdato", "")))
    fs_dir = firmy.FIRMY[kluc].get("folgesedler")
    if fs_dir and (fs_dir / "data").exists():
        for p in sorted((fs_dir / "data").glob("*.json"), key=lambda p: int(p.stem) if p.stem.isdigit() else 0):
            if not p.stem.isdigit():
                continue
            fs = json.loads(p.read_text(encoding="utf-8"))
            out.append(("dodací list", int(p.stem), fs.get("dato", ""), fs.get("kjoper", {}), fs.get("klient_id"),
                        None, fs.get("stav", "vystavený"), ""))
    return out


def patri(doklad, k):
    _, _, _, kunde, kid, *_ = doklad
    return kid == k["id"] if kid else kunde.get("navn", "").strip().lower() == k["navn"].strip().lower()


def kr(x):
    return f"{x:,.0f}".replace(",", " ") if x is not None else "—"


def ukaz(kluc, co):
    k = najdi(kluc, co)
    print(f"[{firmy.FIRMY[kluc]['nazov']}] {k['navn']}  (id: {k['id']})")
    for r in k.get("adresse", []):
        print(f"  {r}")
    for p in POLIA:
        if k.get(p):
            print(f"  {p}: {k[p]}")
    moje = [d for d in doklady(kluc) if patri(d, k)]
    if not moje:
        print("  Zatiaľ žiadne doklady."); return
    print("  Doklady:")
    dlh = 0
    for typ, n, dt, _, _, suma, stav, spl in moje:
        print(f"   {typ:11} {n:>4}  {dt}  {kr(suma):>8} kr  {stav}" + (f" (splatné {spl})" if spl else ""))
        if typ == "faktúra" and stav != "zaplatená":
            dlh += suma
    fakt = sum(d[5] for d in moje if d[0] == "faktúra")
    print(f"  Fakturované spolu {kr(fakt)} kr · nezaplatené {kr(dlh)} kr")


def zoznam(kluc):
    kl = nacitaj(kluc)["klienti"]
    dk = doklady(kluc)
    nazov = firmy.FIRMY[kluc]["nazov"]
    L = [f"# Klienti — {nazov}", "", f"*Generuje `python3 _nastroje/klienti.py zoznam{'' if kluc == 'as' else ' --firma ' + kluc}` — "
         "ručne neupravuj, údaje sú v `" + cesta(kluc).name + "`.*", "",
         "| Klient | id | Adresa | Faktúr | Fakturované (kr) | Nezaplatené (kr) |", "|---|---|---|---:|---:|---:|"]
    for k in kl:
        moje = [d for d in dk if d[0] == "faktúra" and patri(d, k)]
        fakt = sum(d[5] for d in moje)
        dlh = sum(d[5] for d in moje if d[6] != "zaplatená")
        L.append(f"| {k['navn']} | `{k['id']}` | {', '.join(k.get('adresse', []))} | {len(moje)} | {kr(fakt)} | {kr(dlh)} |")
        print(f"{k['id']:28} {k['navn'][:30]:30} faktúr {len(moje)}  nezaplatené {kr(dlh)} kr")
    md = cesta(kluc).parent / f"ZOZNAM_KLIENTOV{'' if kluc == 'as' else '_' + kluc}.md"
    md.write_text("\n".join(L) + "\n", encoding="utf-8")
    bez = sorted({d[3].get("navn") for d in dk if d[3].get("navn") and not any(patri(d, k) for k in kl)})
    if bez:
        print("Na dokladoch, ale nie v zozname:", "; ".join(bez), "→ klienti.py import")
    print(f"{len(kl)} klientov · {md}")


def importuj(kluc):
    kl = nacitaj(kluc)["klienti"]
    mena = {k["navn"].strip().lower() for k in kl}
    nove = 0
    for typ, n, dt, kunde, kid, *_ in sorted(doklady(kluc), key=lambda d: d[2]):
        m = kunde.get("navn", "").strip()
        if m and m.lower() not in mena:
            pridaj(kluc, m, {"adresa": kunde.get("adresse", []), "od": dt,
                             "poznamka": f"Doplnené z dokladu ({typ} {n})."})
            mena.add(m.lower()); nove += 1
    print(f"Import hotový: {nove} nových klientov.")


def main():
    kluc, _, argv = firmy.vyber()
    if len(argv) < 2:
        print(__doc__); sys.exit(1)
    prikaz, a, zv = argv[1], *argumenty(argv[2:])
    if prikaz == "zoznam":
        return zoznam(kluc)
    if prikaz == "import":
        return importuj(kluc)
    if prikaz in ("ukaz", "hladaj", "pridaj", "uprav") and not zv:
        sys.exit(f"Chýba {'meno' if prikaz == 'pridaj' else 'klient'}.")
    if prikaz == "ukaz":
        return ukaz(kluc, zv[0])
    if prikaz == "hladaj":
        t = zv[0].lower()
        for k in nacitaj(kluc)["klienti"]:
            if t in json.dumps(k, ensure_ascii=False).lower():
                print(f"{k['id']:28} {k['navn']} — {', '.join(k.get('adresse', []))}")
        return
    if prikaz == "pridaj":
        return pridaj(kluc, zv[0], a)
    if prikaz == "uprav":
        return uprav(kluc, zv[0], a)
    sys.exit(f"Neznámy príkaz „{prikaz}“.")


if __name__ == "__main__":
    main()
