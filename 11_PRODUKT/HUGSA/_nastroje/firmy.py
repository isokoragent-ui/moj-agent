#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════════
  FIRMY — každá firma má vlastný priečinok; nič sa nemieša
═══════════════════════════════════════════════════════════════════════
PREČO: človek má často viac firiem (napr. s. r. o. + živnosť) s podobnými
údajmi. Zámena = zlá faktúra, zlý účet, zlé číslovanie. Preto: jedna firma
= jeden priečinok `02_PRACA/firmy/<kľúč>/` s vlastným nastavením, klientmi,
faktúrami, dodacími listami a agendou. Ostatné nástroje si firmu vyberajú
prepínačom --firma <kľúč> (pri jedinej firme netreba).

POUŽITIE:
    python3 _nastroje/firmy.py zoznam                 # aké firmy sú nastavené
    python3 _nastroje/firmy.py nova moja-firma        # založí priečinok + firma.json na vyplnenie
    python3 _nastroje/firmy.py kontrola [--firma X]   # čo v nastavení ešte chýba

PRIEČINOK FIRMY:
    02_PRACA/firmy/<kľúč>/
        firma.json        nastavenie (údaje na doklady, DPH, mena, jazyk dokladov, kategórie…)
        klienti.json      zoznam klientov            (klienti.py)
        faktury/          data/<č>.json, pdf/, ZOZNAM.md   (faktura.py)
        dodacie_listy/    data/<č>.json, pdf/, ZOZNAM.md   (dodaci_list.py)
        agenda/           zaznamy/RRRR-MM.json, reporty/   (agenda.py)
        logo.png          nepovinné — dá sa na doklady
        DOKUMENTY.md      čo firma agentovi nahrala a kam sa to spracovalo
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ZAKLAD = ROOT / "02_PRACA" / "firmy"

VZOR = {
    "nazov": "",
    "adresa": ["", ""],
    "identifikacia": ["IČO: ", "DIČ: "],
    "telefon": "", "email": "", "web": "",
    "ucet": "", "banka": "",
    "mena": "EUR",
    "jazyk_dokladov": "sk",
    "splatnost_dni": 14,
    "platca_dph_od": None,
    "dph_sadzba": 23,
    "dph_obdobie_mesiace": 1,
    "posledne_cislo_faktury": 0,
    "kanaly_prijmov": {"hotovost": "Platby na mieste (hotovosť, karta)", "eshop": "E-shop", "ine": "Iné príjmy"},
    "kategorie_vydavkov": {
        "tovar": {"popis": "Tovar a materiál", "dph": 23},
        "auto": {"popis": "Palivo, servis, parkovanie", "dph": 23},
        "marketing": {"popis": "Reklama, tlač, grafika", "dph": 23},
        "software": {"popis": "Aplikácie, predplatné, domény", "dph": 23},
        "poplatky": {"popis": "Bankové a platobné poplatky", "dph": 0},
        "ine": {"popis": "Iné", "dph": 23}
    },
    "sposoby_platby": ["firemny_ucet", "firemna_karta", "hotovost", "sukromne"],
    "ciel_mesacne_cisty": None,
    "agenda_od": None
}

POVINNE = ["nazov", "adresa", "identifikacia", "ucet", "mena", "jazyk_dokladov"]


def vsetky():
    if not ZAKLAD.exists():
        return {}
    return {p.parent.name: p.parent for p in sorted(ZAKLAD.glob("*/firma.json"))}


def nastavenie(kluc):
    return json.loads((vsetky()[kluc] / "firma.json").read_text(encoding="utf-8"))


def cesty(kluc):
    d = vsetky()[kluc]
    return {"koren": d, "klienti": d / "klienti.json", "faktury": d / "faktury",
            "dodacie_listy": d / "dodacie_listy", "agenda": d / "agenda", "logo": d / "logo.png"}


def vyber(argv=None):
    """Vytiahne --firma X. Pri jedinej firme ju vyberie sama. Vráti (kľúč, zvyšné argumenty)."""
    argv = list(sys.argv if argv is None else argv)
    f = vsetky()
    if "--firma" in argv:
        i = argv.index("--firma")
        if i + 1 >= len(argv) or argv[i + 1] not in f:
            sys.exit(f"--firma musí byť jedna z: {', '.join(f) or '(žiadna — založ: firmy.py nova <kľúč>)'}")
        kluc = argv[i + 1]
        del argv[i:i + 2]
        return kluc, argv
    if len(f) == 1:
        return next(iter(f)), argv
    if not f:
        sys.exit("Zatiaľ nie je nastavená žiadna firma → python3 _nastroje/firmy.py nova <kľúč>")
    sys.exit(f"Je viac firiem — povedz ktorú: --firma {' | '.join(f)}")


def nova(kluc):
    d = ZAKLAD / kluc
    if (d / "firma.json").exists():
        sys.exit(f"Firma „{kluc}“ už existuje: {d}")
    for p in ("faktury/data", "faktury/pdf", "dodacie_listy/data", "dodacie_listy/pdf", "agenda/zaznamy", "agenda/reporty"):
        (d / p).mkdir(parents=True, exist_ok=True)
    (d / "firma.json").write_text(json.dumps(VZOR, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (d / "klienti.json").write_text('{"klienti": []}\n', encoding="utf-8")
    (d / "DOKUMENTY.md").write_text(
        "# Dokumenty od firmy\n\n*Čo firma nahrala do `_inbox/` a kam to agent spracoval.*\n\n"
        "| Dátum | Dokument | Čo s ním agent spravil |\n|---|---|---|\n", encoding="utf-8")
    print(f"Založené: {d}\n→ vyplň {d / 'firma.json'} (agent to robí v /nastav, fáza 3)")


def kontrola(kluc):
    n = nastavenie(kluc)
    chyby = []
    for p in POVINNE:
        v = n.get(p)
        if not v or (isinstance(v, list) and not any(str(x).strip(" :") and not str(x).rstrip().endswith(":") for x in v)):
            chyby.append(f"chýba alebo je prázdne: {p}")
    if n.get("jazyk_dokladov") not in ("sk", "no", "en"):
        chyby.append("jazyk_dokladov musí byť sk / no / en")
    print(f"[{kluc}] {n.get('nazov') or '(bez názvu)'} — " + ("nastavenie v poriadku" if not chyby else f"{len(chyby)} vecí chýba"))
    for c in chyby:
        print("  ✗", c)
    return not chyby


def main():
    a = sys.argv[1:]
    if not a or a[0] == "zoznam":
        f = vsetky()
        if not f:
            print("Žiadna firma. Založ: python3 _nastroje/firmy.py nova <kľúč>")
        for k in f:
            print(f"{k:20} {nastavenie(k).get('nazov') or '(nevyplnené)'}")
        return
    if a[0] == "nova" and len(a) > 1:
        return nova(a[1])
    if a[0] == "kontrola":
        kluc, _ = vyber()
        sys.exit(0 if kontrola(kluc) else 2)
    print(__doc__); sys.exit(1)


if __name__ == "__main__":
    main()
