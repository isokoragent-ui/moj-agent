#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════════
  OSLOVOVANIE FIRIEM — zoznamy podľa odvetví, denná dávka, upratovanie
═══════════════════════════════════════════════════════════════════════
PREČO: B2B e-maily (sklenárstva, tréningové centrá, upratovacie firmy,
Airbnb…) — každé odvetvie vo vlastnom priečinku, nič sa nemieša.
DATABÁZA = jediný zdroj pravdy (odoslaná pošta sa neprehľadáva):
  odvetvia/*/kontakty.csv  každá firma, jej stav a dátumy — riadok sa NIKDY nemaže
  ODOSLANE.csv             denník odoslaných: 1 riadok = 1 e-mail; druhá poistka proti duplicite
  DATABAZA.md              čitateľný prehľad pre Luka, vyrába sa sám po každej zmene
Postup a pravidlá → 02_PRACA/oslovovanie/README.md

NIČ NEODOSIELA. Odosiela hlavné okno cez Gmail (salg@) → pravidlá v README.

    python3 _nastroje/oslovovanie.py prehlad
    python3 _nastroje/oslovovanie.py zber sklenarstva [--max 40] [--aj-bez-emailu] [--aj-enk]
    python3 _nastroje/oslovovanie.py weby treningove_centra      (e-maily z webov firiem)
    python3 _nastroje/oslovovanie.py najdiweb treningove_centra 0 400 > a.json ; … webyzapis treningove_centra a.json
    python3 _nastroje/oslovovanie.py doplnit <orgnr> <email> [zdroj-URL] [--meno "Meno, rola"]
    python3 _nastroje/oslovovanie.py domeny                    (vyradí adresy, ktorých doména neprijíma poštu; beží aj v davke)
    python3 _nastroje/oslovovanie.py davka [--pocet 15] [--datum 2026-12-21]
    python3 _nastroje/oslovovanie.py odoslane <orgnr>[:<gmail-vlákno>] … [--datum D]
    python3 _nastroje/oslovovanie.py odpoved <orgnr|e-mail> zaujem|dialog|nezaujem|odhlaseny|bounce|autoodpoved [poznámka] [--krok "čo ďalej"]
    python3 _nastroje/oslovovanie.py najdi <e-mail|orgnr|názov>    (písali sme im už?)
    python3 _nastroje/oslovovanie.py kontrola                       (duplicity, nezrovnalosti)
    python3 _nastroje/oslovovanie.py upratat [--datum D]

STAVY v kontakty.csv:
  doplnit (firma sedí, chýba e-mail — doplní hľadač z webu alebo Luk) → novy → e1 (prvý e-mail odišiel) → e2 (pripomienka odišla)
  mimo = do odvetvia nepatrí, neposiela sa
  osobna = známe je len meno@firma.no → NEPOSIELAŤ (§ 15, výklad Forbrukertilsynet), hľadať post@ alebo volať
  odpoveď: zaujem (chcú viac) → dialog (píšeme si, dalsi_krok = čo ďalej)
  uzavreté, UŽ NIKDY nepísať: bez_odpovede · nezaujem · odhlaseny · bounce (adresa neexistuje)
  autoodpoved = len poznámka, stav sa nemení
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
LOG = PRIEC / "ODOSLANE.csv"
DATABAZA = PRIEC / "DATABAZA.md"
NAST = PRIEC / "nastavenie.json"
DAVKY = PRIEC / "davky"

POLIA = ["orgnr", "navn", "forma", "kommune", "priorita", "epost", "telefon", "web",
         "naeringskode", "aktivitet", "stav", "pridane", "e1", "e2", "odpoved", "poznamka", "zdroj",
         "vlakno", "dalsi_krok"]
POLIA_LOG = ["datum", "typ", "epost", "orgnr", "navn", "odvetvie", "vlakno"]
UZAVRETE = {"bez_odpovede", "nezaujem", "odhlaseny", "bounce"}
ODPOVEDE = ["zaujem", "dialog", "nezaujem", "odhlaseny", "bounce", "autoodpoved"]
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


def log():
    if not LOG.exists():
        return []
    with LOG.open(encoding="utf-8") as h:
        return list(csv.DictReader(h))


def do_logu(odv, r, typ, kedy):
    nove = not LOG.exists()
    with LOG.open("a", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, fieldnames=POLIA_LOG)
        if nove:
            w.writeheader()
        w.writerow({"datum": kedy.isoformat(), "typ": typ, "epost": r["epost"].lower(), "orgnr": r["orgnr"],
                    "navn": r["navn"], "odvetvie": odv, "vlakno": r.get("vlakno", "")})


def prekazka(r, typ, zaznamy):
    """Prečo sa tejto firme NESMIE poslať E1/E2; prázdne = smie. Pozerá stav aj denník odoslaných."""
    mail = r["epost"].lower()
    na_adresu = [z["typ"] for z in zaznamy if z["epost"] == mail]
    firme = [z for z in zaznamy if z["orgnr"] == r["orgnr"]]
    if not mail:
        return "chýba e-mail"
    if osobna_adresa(mail) or sukromny(mail):
        return "osobná alebo súkromná adresa"
    if typ == "E1":
        if r["stav"] != "novy":
            return f"stav {r['stav']}"
        if na_adresu:
            return f"na {mail} už odišlo: {', '.join(na_adresu)}"
        if firme and " bounce" not in r["poznamka"]:
            return f"firme sme už písali na {firme[0]['epost']}"
        return ""
    if r["stav"] != "e1":
        return f"stav {r['stav']}"
    if na_adresu != ["E1"]:
        return f"v denníku odoslaných je {na_adresu or 'nič'}, čakám práve jedno E1"
    return ""


def vsetky_znamy():
    """orgnr a domény, ktoré už sú v niektorom zozname alebo v denníku — nikdy dvakrát."""
    org, dom = set(), set()
    for z in log():
        org.add(z["orgnr"]); dom.add(z["epost"].split("@")[-1])
    for o in odvetvia():
        for r in citaj(o):
            org.add(r["orgnr"])
            if r.get("epost") and not sukromny(r["epost"]):
                dom.add(r["epost"].split("@")[-1].lower())
    return org, dom


def najdi(kluc):
    """Podľa orgnr alebo e-mailu."""
    for o in odvetvia():
        riadky = citaj(o)
        for r in riadky:
            if r["orgnr"] == kluc or (r["epost"] and r["epost"].lower() == kluc.lower()):
                return o, riadky, r
    sys.exit(f"{kluc} nie je v žiadnom zozname")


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
    pouzite |= {z["epost"].split("@")[1] for z in log()}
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


def prijima_postu(domena):
    """MX záznam domény: True/False, None = nedalo sa zistiť (vtedy adresu nemeníme)."""
    for _ in range(3):
        try:
            with urllib.request.urlopen(f"https://dns.google/resolve?type=MX&name={urllib.parse.quote(domena)}", timeout=8) as h:
                j = json.load(h)
        except Exception:
            continue
        if j.get("Status") == 3:            # doména neexistuje
            return False
        if j.get("Status") == 0:
            return any(a["type"] == 15 and a["data"].split()[-1] != "." for a in j.get("Answer", []))
    return None


def domeny(argv=None):
    """Pripravené adresy, ktorých doména neprijíma poštu → späť na doplnit (inak by sa e-mail vrátil)."""
    for o in odvetvia():
        riadky = citaj(o)
        novi = [r for r in riadky if r["stav"] == "novy"]
        with ThreadPoolExecutor(10) as ex:
            vysl = list(ex.map(lambda r: prijima_postu(r["epost"].split("@")[1]), novi))
        zle = [r for r, v in zip(novi, vysl) if v is False]
        for r in zle:
            print(f"  VYRADENÉ {r['navn']}: doména {r['epost']} neprijíma poštu")
            r["poznamka"] = (r["poznamka"] + f" nefunkčná adresa {r['epost']}").strip()
            r["epost"], r["stav"] = "", "doplnit"
        if zle:
            zapis(o, riadky)
        nezistene = sum(v is None for v in vysl)
        if nezistene:
            print(f"  {o}: {nezistene} domén sa nepodarilo overiť")


def davka(argv):
    domeny()
    kedy = dnes(argv)
    n = nast()
    limit = int(argv[argv.index("--pocet") + 1]) if "--pocet" in argv else max(0, limit_dna(kedy) - sum(z["datum"] == kedy.isoformat() for z in log()))
    vyber, zaznamy, stop = [], log(), []
    # 1) pripomienky, ktoré sú na rade (E1 pred ≥ N pracovnými dňami, bez odpovede)
    for o in odvetvia():
        for r in citaj(o):
            if r["stav"] == "e1" and prac_dni(date.fromisoformat(r["e1"]), kedy) >= n["pripomienka_po_prac_dnoch"]:
                p = prekazka(r, "E2", zaznamy)
                p = p or ("" if n.get("pripomienky_schvalene") else "pripomienky ešte Luk neschválil")
                stop.append((r, p)) if p else vyber.append((o, r, "E2"))
    # 2) noví — striedavo z odvetví, ktoré sú zapnuté, najbližšie obce najprv
    rady, adresy = {}, set()
    for o in odvetvia():
        if not cfg(o).get("aktivne", True):
            continue
        rady[o] = []
        for r in citaj(o):
            if r["stav"] != "novy":
                continue
            p = prekazka(r, "E1", zaznamy) or ("adresa je v zozname dvakrát" if r["epost"].lower() in adresy else "")
            if p:
                stop.append((r, p)); continue
            adresy.add(r["epost"].lower())
            rady[o].append(r)
    while len(vyber) < limit and any(rady.values()):
        for o in list(rady):
            if rady[o] and len(vyber) < limit:
                vyber.append((o, rady[o].pop(0), "E1"))
    vyber = vyber[:limit]        # pripomienky majú prednosť, ale denný limit platí aj pre ne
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
    for r, p in stop:
        print(f"  VYNECHANÉ {r['navn']}: {p}")


def odoslane(argv):
    """Zapíše sa hneď po odoslaní KAŽDÉHO e-mailu. E1→E2 len ak už prešiel čas pripomienky (omylom dvakrát = nič)."""
    kedy = dnes(argv)
    for a in argv:
        orgnr, _, vlakno = a.partition(":")
        if not (orgnr.isdigit() and len(orgnr) == 9):
            continue
        o, riadky, r = najdi(orgnr)
        typ = "E1" if r["stav"] == "novy" else "E2"
        p = prekazka(r, typ, log())
        if not p and typ == "E2" and prac_dni(date.fromisoformat(r["e1"]), kedy) < nast()["pripomienka_po_prac_dnoch"]:
            p = f"E1 odišlo {r['e1']}, na pripomienku je skoro"
        if p:
            print(f"{orgnr} {r['navn']}: NEZAPÍSANÉ — {p}"); continue
        r["stav"] = r_stav = typ.lower()
        r[r_stav] = kedy.isoformat()
        r["vlakno"] = vlakno or r.get("vlakno") or ""
        do_logu(o, r, typ, kedy)
        zapis(o, riadky)
        print(f"{orgnr} {r['navn']}: → {r['stav']}")
    databaza()


def doplnit(argv):
    orgnr, mail = argv[0], argv[1].strip().lower()
    if sukromny(mail):
        sys.exit(f"{mail}: súkromná schránka (gmail, hotmail…) — nepridávam, § 15")
    meno = argv[argv.index("--meno") + 1] if "--meno" in argv else ""
    zdroj = next((a for a in argv[2:] if a.startswith("http")), "")
    o, riadky, r = najdi(orgnr)
    for z in log():
        if z["epost"] == mail:
            sys.exit(f"{mail}: sem sme už písali {z['datum']} ({z['navn']}) — nepridávam")
    for x in odvetvia():
        for y in citaj(x):
            if y["epost"].lower() == mail and y["orgnr"] != orgnr:
                sys.exit(f"{mail}: už je v zozname pri {y['navn']} ({x}) — nepridávam")
    if r["stav"] in ("e1", "e2", "zaujem", "dialog", "bez_odpovede", "nezaujem", "odhlaseny", "mimo"):
        sys.exit(f"{r['navn']}: stav {r['stav']} — adresu nemením")
    if r["stav"] == "bounce":               # nedoručené → nová adresa smie dostať prvý e-mail
        r["stav"], r["e1"], r["e2"], r["vlakno"] = "doplnit", "", "", ""
    r["epost"] = mail
    r["zdroj"] = zdroj or r.get("zdroj", "")
    if meno:
        r["poznamka"] = (r.get("poznamka", "") + f" kontakt: {meno}").strip()
    if r["stav"] in ("doplnit", "osobna", "novy"):
        r["stav"] = stav_podla(mail)
    zapis(o, riadky)
    print(f"{r['navn']}: e-mail {mail} → {r['stav']}")


def odpoved(argv):
    if len(argv) < 2 or argv[1] not in ODPOVEDE:
        sys.exit(f"odpoved <orgnr|e-mail> {'|'.join(ODPOVEDE)} [poznámka] [--krok …]")
    stav, kedy = argv[1], dnes(argv)
    o, riadky, r = najdi(argv[0])
    if not r["e1"]:
        sys.exit(f"{r['navn']}: ešte sme im nepísali (stav {r['stav']}) — nemením")
    zvysok, pozn, i = argv[2:], [], 0
    while i < len(zvysok):
        if zvysok[i] in ("--krok", "--datum"):
            if zvysok[i] == "--krok":
                r["dalsi_krok"] = zvysok[i + 1]
            i += 2; continue
        pozn.append(zvysok[i]); i += 1
    if stav != "autoodpoved":
        r["stav"], r["odpoved"] = stav, kedy.isoformat()
        if stav in UZAVRETE:
            r["dalsi_krok"] = ""
    zaznam = f"{kedy.isoformat()} {stav}" + (": " + " ".join(pozn) if pozn else "")
    r["poznamka"] = " | ".join(x for x in (r.get("poznamka", ""), zaznam) if x)
    zapis(o, riadky)
    databaza()
    print(f"{r['navn']}: {stav}" + (" — uzavreté, už im nepíšeme" if stav in UZAVRETE else ""))


def upratat(argv):
    kedy = dnes(argv)
    dni = nast()["bez_odpovede_po_prac_dnoch"]
    spolu = 0
    for o in odvetvia():
        riadky = citaj(o)
        for r in riadky:
            if r["stav"] == "e2" and prac_dni(date.fromisoformat(r["e2"]), kedy) >= dni:
                r["stav"] = "bez_odpovede"; spolu += 1
                print(f"  [{o}] {r['navn']} → bez_odpovede")
        zapis(o, riadky)
    databaza()
    print(f"Uzavreté bez odpovede: {spolu}")


def po_prac_dnoch(od, n):
    d = od
    while n:
        d += timedelta(days=1)
        n -= d.weekday() < 5
    return d


def databaza(argv=None):
    """DATABAZA.md — všetky oslovené firmy podľa stavu + adresy, ktoré čakajú."""
    n = nast()
    vs = [(o, r) for o in odvetvia() for r in citaj(o)]
    out = ["# Databáza oslovených firiem", "",
           "*Vyrába sa sama z `kontakty.csv` a `ODOSLANE.csv` — ručne neupravovať.*", "",
           f"**Spolu odoslaných e-mailov:** {len(log())} · **posledný:** {max((z['datum'] for z in log()), default='—')}", ""]
    b = lambda t: str(t).replace("|", "·")

    def cast(nadpis, stavy, stlpce, hodnoty):
        rs = sorted([x for x in vs if x[1]["stav"] in stavy], key=lambda x: (x[1]["e1"], x[1]["navn"]))
        out.extend([f"## {nadpis} — {len(rs)}", ""])
        if rs:
            out.append("| Firma | E-mail | " + " | ".join(stlpce) + " |")
            out.append("|" + "---|" * (len(stlpce) + 2))
            out.extend(f"| {b(r['navn'])} ({r['kommune'].title()}) | {r['epost']} | " + " | ".join(b(v) for v in hodnoty(o, r)) + " |" for o, r in rs)
            out.append("")

    cast("💬 Prebieha dialóg / majú záujem", ("zaujem", "dialog"), ["Stav", "Odpísali", "Ďalší krok", "Poznámka"],
         lambda o, r: (r["stav"], r["odpoved"], r["dalsi_krok"], r["poznamka"]))
    cast("📤 Prvý e-mail odoslaný, čakáme", ("e1",), ["Odoslané", "Pripomienka od", "Poznámka"],
         lambda o, r: (r["e1"], po_prac_dnoch(date.fromisoformat(r["e1"]), n["pripomienka_po_prac_dnoch"]), r["poznamka"]))
    cast("🔔 Pripomienka odoslaná — ďalej už nepíšeme", ("e2",), ["Prvý e-mail", "Pripomienka", "Uzavrie sa"],
         lambda o, r: (r["e1"], r["e2"], po_prac_dnoch(date.fromisoformat(r["e2"]), n["bez_odpovede_po_prac_dnoch"])))
    cast("⛔ Odmietli", ("nezaujem", "odhlaseny"), ["Odpísali", "Poznámka"], lambda o, r: (r["odpoved"], r["poznamka"]))
    cast("🔕 Neozvali sa ani po pripomienke", ("bez_odpovede",), ["Prvý e-mail", "Pripomienka"], lambda o, r: (r["e1"], r["e2"]))
    cast("✉️ Nedoručené — hľadať inú adresu", ("bounce",), ["Zistené"], lambda o, r: (r["odpoved"],))
    cast("🚫 Neoslovovať (vyradené)", ("mimo",), ["Odvetvie", "Dôvod"], lambda o, r: (o, r["poznamka"]))
    cast("🕓 Pripravené na oslovenie", ("novy",), ["Odvetvie", "Poznámka"], lambda o, r: (o, r["poznamka"]))
    DATABAZA.write_text("\n".join(out) + "\n", encoding="utf-8")


def hladaj(argv):
    q = " ".join(argv).lower()
    nasiel = False
    for o in odvetvia():
        for r in citaj(o):
            if q in (r["epost"] + "|" + r["orgnr"] + "|" + r["navn"]).lower():
                nasiel = True
                print(f"[{o}] {r['navn']} · {r['epost'] or '—'} · stav {r['stav']} · E1 {r['e1'] or '—'} · E2 {r['e2'] or '—'} · odpoveď {r['odpoved'] or '—'}"
                      + (f" · {r['poznamka']}" if r["poznamka"] else "") + (f" · ďalej: {r['dalsi_krok']}" if r["dalsi_krok"] else ""))
    if not nasiel:
        print("nie je v databáze")


def kontrola(argv):
    """Sedí stav firiem s denníkom odoslaných? Nie je adresa niekde dvakrát?"""
    from collections import Counter
    chyby, zaznamy = [], log()
    vs = [(o, r) for o in odvetvia() for r in citaj(o)]
    for pole in ("epost", "orgnr"):
        for k, v in Counter(r[pole].lower() for _, r in vs if r[pole]).items():
            if v > 1:
                chyby.append(f"{pole} {k} je v zoznamoch {v}×")
    for k, v in Counter((z["epost"], z["typ"]) for z in zaznamy).items():
        if v > 1:
            chyby.append(f"{k[0]}: {k[1]} odoslané {v}×")
    v_logu = {(z["orgnr"], z["epost"], z["typ"], z["datum"]) for z in zaznamy}
    v_zoz = {(r["orgnr"], r["epost"].lower(), t.upper(), r[t]) for _, r in vs for t in ("e1", "e2") if r[t]}
    nove_adresy = {r["orgnr"] for _, r in vs if " bounce" in r["poznamka"]}
    chyby += [f"v zozname áno, v denníku nie: {x}" for x in sorted(v_zoz - v_logu)]
    chyby += [f"v denníku áno, v zozname nie: {x}" for x in sorted(v_logu - v_zoz) if x[0] not in nove_adresy]
    print("\n".join("CHYBA " + c for c in chyby) or f"kontrola OK · firiem {len(vs)} · odoslaných {len(zaznamy)}")
    if chyby:
        sys.exit(1)


def prehlad(argv):
    kedy = dnes(argv)
    print(f"Dnes {kedy} · limit dňa {limit_dna(kedy)} (zahrievanie od {nast()['start_odosielania']})")
    stlpce = ["doplnit", "novy", "osobna", "e1", "e2", "zaujem", "dialog", "nezaujem", "odhlaseny", "bez_odpovede", "bounce", "mimo"]
    print(f"{'odvetvie':24} " + " ".join(f"{s[:8]:>8}" for s in stlpce) + "  aktívne")
    for o in odvetvia():
        rs = citaj(o)
        print(f"{o:24} " + " ".join(f"{sum(r['stav'] == s for r in rs):>8}" for s in stlpce) + f"  {'áno' if cfg(o).get('aktivne', True) else 'nie'}")
    databaza()
    kontrola([])


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    prikaz, argv = sys.argv[1], sys.argv[2:]
    {"zber": zber, "domeny": domeny, "davka": davka, "odoslane": odoslane, "odpoved": odpoved,
     "upratat": upratat, "weby": weby, "najdiweb": najdiweb, "webyzapis": webyzapis, "prehlad": prehlad,
     "databaza": databaza, "najdi": hladaj, "kontrola": kontrola, "doplnit": doplnit}.get(prikaz, lambda a: sys.exit(__doc__))(argv)
