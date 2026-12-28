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
    python3 _nastroje/oslovovanie.py weby treningove_centra      (e-maily z webov firiem)
    python3 _nastroje/oslovovanie.py najdiweb treningove_centra 0 400 > a.json ; … webyzapis treningove_centra a.json
    python3 _nastroje/oslovovanie.py doplnit <orgnr> <email> [zdroj-URL] [--meno "Meno, rola"]
    python3 _nastroje/oslovovanie.py davka [--pocet 15] [--datum 2026-12-21]
    python3 _nastroje/oslovovanie.py odoslane <orgnr> [<orgnr> …] [--datum D]
    python3 _nastroje/oslovovanie.py odpoved <orgnr> zaujem|nezaujem|odhlaseny|bounce [poznámka]
    python3 _nastroje/oslovovanie.py upratat [--datum D]

STAVY v kontakty.csv:
  doplnit (firma sedí, chýba e-mail — doplní hľadač z webu alebo Luk) → novy → e1 (prvý e-mail odišiel) → e2 (pripomienka odišla)
  mimo = do odvetvia nepatrí, neposiela sa
  osobna = známe je len meno@firma.no → NEPOSIELAŤ (§ 15, výklad Forbrukertilsynet), hľadať post@ alebo volať
  → odpoveď: zaujem (ostáva v zozname, rieši sa ručne)
  → archív (ODOSLANE.csv): bez_odpovede · nezaujem · odhlaseny · bounce
"""
import csv, html, json, re, sys, urllib.request, urllib.parse, urllib.robotparser
from concurrent.futures import ThreadPoolExecutor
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


VSEOBECNE = {"post", "epost", "e-post", "firmapost", "postmottak", "info", "kontakt", "contact", "mail", "booking",
             "resepsjon", "resepsjonen", "kundeservice", "kundesenter", "salg", "admin", "administrasjon", "kontor",
             "office", "service", "ordre", "hei", "hello", "hallo", "support", "medlem", "medlemsservice", "trening",
             "treningssenter", "senter", "gym", "drift"}


def osobna_adresa(mail):
    """meno@firma.no patrí konkrétnemu človeku → § 15 zakazuje aj v práci. post@/info@/nazovfirmy@ = firma.
    Pri pochybnosti radšej True (Forbrukertilsynet: odosielateľ sa musí uistiť)."""
    lok, _, dom = mail.lower().partition("@")
    zaklad = re.sub(r"[^a-z0-9]", "", dom.rsplit(".", 1)[0])
    return lok not in VSEOBECNE and re.sub(r"[^a-z0-9]", "", lok) != zaklad


def stav_podla(mail):
    return "doplnit" if not mail else ("osobna" if osobna_adresa(mail) else "novy")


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
    q = {"naeringskode": ",".join(kody), "size": "200", "page": str(stranka)}
    if kommuner:                       # prázdne = celé Nórsko
        q["kommunenummer"] = ",".join(kommuner)
    url = "https://data.brreg.no/enhetsregisteret/api/enheter?" + urllib.parse.urlencode(q)
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)


def zorad(riadky):
    riadky.sort(key=lambda r: (r["stav"] != "novy", int(r.get("priorita") or 9), r["navn"]))


def zber(argv):
    odv = argv[0]
    c = cfg(odv)
    mx = int(argv[argv.index("--max") + 1]) if "--max" in argv else 50
    aj_enk = "--aj-enk" in argv
    bez_mailu = "--aj-bez-emailu" in argv
    formy = c.get("formy", FORMY_OK) + (["ENK"] if aj_enk else [])
    kommuner = [] if c.get("cele_norsko") else [k for k, (_, p) in KOMUNY.items() if p <= c.get("max_priorita_obce", 3)]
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
            if sukromny(mail):
                preskocene["sukromny_email"] += 1; mail = ""     # firma ostáva, súkromná schránka nie
                if not bez_mailu:
                    continue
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
                "stav": stav_podla(mail), "pridane": date.today().isoformat(),
                "zdroj": "brreg" if mail else "",
            })
            org.add(e["organisasjonsnummer"])
            if d_mail:
                dom.add(d_mail)
            pridane += 1
        stranka += 1
        if stranka >= d.get("page", {}).get("totalPages", 0):
            break
    zorad(riadky)
    # meno@ v dávke nikdy — aj staré riadky
    for r in riadky:
        if r["stav"] == "novy" and osobna_adresa(r["epost"]):
            r["stav"] = "osobna"
    zapis(odv, riadky)
    print(f"{odv}: pridaných {pridane} · spolu v zozname {len(riadky)}")
    print("preskočené:", ", ".join(f"{k} {v}" for k, v in preskocene.items() if v))


# ─── e-maily z webov firiem ──────────────────────────────────────────
UA = "Mozilla/5.0 (compatible; kontakt-sjekk/1.0)"
RE_MAIL = re.compile(r"[a-z0-9._+-]+@[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,}", re.I)


def stiahni(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=8) as r:
            if "html" not in r.headers.get("Content-Type", "html"):
                return "", url
            return html.unescape(r.read(1_500_000).decode("utf-8", "replace")), r.geturl()
    except Exception:
        return "", url


def koren(host):
    return ".".join(host.lower().removeprefix("www.").split(".")[-2:])


def z_webu(web):
    """Vráti (mail, url) — len všeobecnú adresu na vlastnej doméne firmy. Max 4 stránky, rešpektuje robots.txt."""
    web = web if web.startswith("http") else "https://" + web
    host = urllib.parse.urlparse(web).netloc
    if not host or any(x in host for x in ("facebook.", "instagram.", "linktr.ee")):
        return None
    rob = urllib.robotparser.RobotFileParser()
    txt, _ = stiahni(f"https://{host}/robots.txt")
    rob.parse([] if "<" in txt[:200] else txt.splitlines())
    fronta, videne = [web, f"https://{host}/kontakt", f"https://{host}/kontakt-oss"], set()
    while fronta and len(videne) < 4:
        u = fronta.pop(0)
        if u in videne or not rob.can_fetch(UA, u):
            videne.add(u); continue
        videne.add(u)
        t, kon = stiahni(u)
        if not t:
            continue
        dom = koren(urllib.parse.urlparse(kon).netloc)
        for m in RE_MAIL.findall(urllib.parse.unquote(t)):
            m = m.lower().strip(".")
            if koren(m.split("@")[1]) in (dom, koren(host)) and not osobna_adresa(m) and not sukromny(m):
                return m, kon
        odk = [urllib.parse.urljoin(kon, h) for h in re.findall(r'href="([^"#]+)"', t) if "konta" in h.lower()]
        fronta = [o for o in odk if koren(urllib.parse.urlparse(o).netloc) == dom][:2] + fronta
    return None


def hladaj_web(r):
    """Skúsi <nazov>.no a uzná ho LEN ak stránka obsahuje org. číslo alebo celý názov firmy."""
    n = re.sub(r"\b(as|asa|da|ans|sa|nuf)\b", " ", r["navn"].lower()).strip()
    holy = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9æøå]+", " ", n)).strip()
    slug = holy.replace("æ", "ae").replace("ø", "o").replace("å", "a")
    if len(slug) < 5:
        return None
    for d in dict.fromkeys([slug.replace(" ", ""), slug.replace(" ", "-")]):
        t, kon = stiahni(f"https://{d}.no")
        if not t or koren(urllib.parse.urlparse(kon).netloc) != d + ".no":
            continue
        text = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9æøå]+", " ", re.sub(r"<[^>]+>", " ", t).lower()))
        if r["orgnr"] in text.replace(" ", "") or (holy in text and " " in holy):
            return d + ".no"
    return None


def najdiweb(argv):
    """najdiweb <odvetvie> <od> <do> — po častiach, aby jeden beh trval krátko; vypíše JSON {orgnr: web}."""
    c = [r for r in citaj(argv[0]) if r["stav"] == "doplnit" and not r["web"]]
    c = c[int(argv[1]):int(argv[2])]
    with ThreadPoolExecutor(25) as ex:
        v = list(ex.map(hladaj_web, c))
    print(json.dumps({r["orgnr"]: w for r, w in zip(c, v) if w}))


def webyzapis(argv):
    """webyzapis <odvetvie> <subor.json …> — doplní nájdené weby do zoznamu."""
    m = {}
    for f in argv[1:]:
        m.update(json.loads(Path(f).read_text()))
    riadky = citaj(argv[0])
    for r in riadky:
        if not r["web"] and r["orgnr"] in m:
            r["web"] = m[r["orgnr"]]
    zapis(argv[0], riadky)
    print(f"doplnených webov {len(m)}")


def weby(argv):
    odv = argv[0]
    riadky = citaj(odv)
    ciel = []
    for r in riadky:
        if r["stav"] not in ("doplnit", "osobna"):
            continue
        w = r["web"] or (r["epost"].split("@")[1] if r["epost"] else "")
        if w:
            ciel.append((r, w))
    pouzite = {r["epost"].split("@")[1] for o in odvetvia() for r in citaj(o) if r["epost"] and r["stav"] != "osobna"}
    pouzite |= {a["epost_domena"].lower() for a in archiv()}
    n = 0
    with ThreadPoolExecutor(20) as ex:
        for (r, w), v in zip(ciel, ex.map(lambda x: z_webu(x[1]), ciel)):
            if not v:
                continue
            d = v[0].split("@")[1]
            if d in pouzite:            # reťazec / dve firmy na jednej doméne → len raz
                r["poznamka"] = (r["poznamka"] + f" rovnaká doména už v zozname ({d})").strip(); continue
            pouzite.add(d)
            r["epost"], r["zdroj"], r["stav"] = v[0], v[1], "novy"
            n += 1
    zorad(riadky)
    zapis(odv, riadky)
    print(f"{odv}: prečítaných webov {len(ciel)}, nových e-mailov {n}")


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
    if r["stav"] in ("doplnit", "osobna", "novy"):
        r["stav"] = stav_podla(mail)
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
    print(f"{'odvetvie':24} {'doplnit':>7} {'novy':>5} {'osobna':>7} {'e1':>4} {'e2':>4} {'zaujem':>7}  aktívne")
    for o in odvetvia():
        rs = citaj(o)
        p = lambda s: sum(1 for r in rs if r["stav"] == s)
        print(f"{o:24} {p('doplnit'):>7} {p('novy'):>5} {p('osobna'):>7} {p('e1'):>4} {p('e2'):>4} {p('zaujem'):>7}  {'áno' if cfg(o).get('aktivne', True) else 'nie'}")
    a = archiv()
    if a:
        from collections import Counter
        print("archív:", dict(Counter(x["stav"] for x in a)))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    prikaz, argv = sys.argv[1], sys.argv[2:]
    {"zber": zber, "davka": davka, "odoslane": odoslane, "odpoved": odpoved,
     "upratat": upratat, "weby": weby, "najdiweb": najdiweb, "webyzapis": webyzapis, "prehlad": prehlad, "doplnit": doplnit}.get(prikaz, lambda a: sys.exit(__doc__))(argv)
