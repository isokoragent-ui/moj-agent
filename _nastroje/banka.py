#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════════
  BANKA — výpisy z účtu firmy + párovanie s dokladmi
═══════════════════════════════════════════════════════════════════════
PREČO: doklady boli „poprehadzované“ (karta živnosti, súkromne, e-mail).
Výpis z banky je jediný úplný zoznam pohybov → každý pohyb musí mať doklad
(faktúru, bloček, regnskapsbilag) alebo vysvetlenie. Čo nemá, ide do zoznamu
„Treba riešiť“ pre Luka a účtovníčku.

POUŽITIE:
    python3 _nastroje/banka.py            # kontrola zostatkov + párovanie → <agenda>/banka/PAROVANIE_<rok>.md
    python3 _nastroje/banka.py 2026       # konkrétny rok
    ... --firma zivnost                   # bez prepínača = AS

DÁTA  <agenda>/banka/<rok>.json:
    {"ucet", "banka", "rok", "vypisy": [{"nr", "od", "do", "zaciatok", "koniec",
       "pohyby": [{"datum", "text", "von", "dnu", "ref", "typ", "par", "poznamka"}]}]}
    par = "faktura:<č.>"            → vlastná vystavená faktúra (02_PRACA/faktury/data)
          "<zdroj zo zaznamov>"     → výdavok/príjem v agende (pole zdroj, napr. faktura:RVO-924994)
          "regnskapsbilag:<obdobie>"→ bankový poplatok (doklad = regnskapsbilag z banky)
          "vysvetlene:<text>"       → Luk vysvetlil, doklad netreba (napr. prevod medzi účtami)
    ciastocne: true → pohyb je len časť dokladu (zvyšok zápočtom/inak), suma sa neporovnáva.
    bez par = nespárované → „Treba riešiť“.
"""
import json, sys
from datetime import date
import firmy

kluc, F, argv = firmy.vyber()
ROK = int(argv[1]) if len(argv) > 1 else date.today().year
KOREN = F["agenda"]
DATA = KOREN / "banka" / f"{ROK}.json"
VYSTUP = KOREN / "banka" / f"PAROVANIE_{ROK}.md"


def kr(x):
    s = f"{abs(x):,.2f}".replace(",", " ").replace(".", ",")
    return ("−" if x < 0 else "") + (s[:-3] if s.endswith(",00") else s)


def dt(s):
    d = date.fromisoformat(s)
    return f"{d.day}. {d.month}."


def nacitaj_faktury():
    out = {}
    for p in (F["faktury"] / "data").glob("*.json"):
        f = json.loads(p.read_text(encoding="utf-8"))
        spolu = 0.0
        for l in f["linjer"]:
            b = float(l["pris"]) * float(l.get("antall", 1))
            spolu += b * (1 + float(l.get("mva", 0)) / 100)
        out[f"faktura:{f['cislo']}"] = (round(spolu, 2), f)
    return out


def nacitaj_zaznamy():
    out = {}
    for p in sorted((KOREN / "zaznamy").glob(f"{ROK}-*.json")):
        for z in json.loads(p.read_text(encoding="utf-8")).get("zaznamy", []):
            if z.get("zdroj"):
                out[z["zdroj"]] = z
    return out


def main():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    fak, zaz = nacitaj_faktury(), nacitaj_zaznamy()
    chyby, riesit, sparovane = [], [], 0
    pouzite = set()
    riadky = []
    predch = None
    sucty = {}   # jeden doklad môže pokryť viac riadkov (napr. regnskapsbilag = všetky poplatky obdobia)
    for v in d["vypisy"]:
        for p in v["pohyby"]:
            if p.get("par"):
                sucty[p["par"]] = sucty.get(p["par"], 0) + p.get("von", 0) - p.get("dnu", 0)
    for v in d["vypisy"]:
        if predch is not None and abs(predch - v["zaciatok"]) > 0.005:
            chyby.append(f"Výpis {v['nr']}: začiatok {kr(v['zaciatok'])} ≠ koniec predchádzajúceho {kr(predch)}")
        zost = v["zaciatok"] + sum(p.get("dnu", 0) - p.get("von", 0) for p in v["pohyby"])
        if abs(zost - v["koniec"]) > 0.005:
            chyby.append(f"Výpis {v['nr']}: vypočítaný zostatok {kr(zost)} ≠ na výpise {kr(v['koniec'])} — chýba alebo je zle prepísaný pohyb")
        predch = v["koniec"]
        riadky.append(f"\n### Výpis {v['nr']} · {dt(v['od'])}–{dt(v['do'])} · zostatok {kr(v['zaciatok'])} → {kr(v['koniec'])}\n")
        riadky.append("| Dátum | Pohyb | Suma | Doklad |\n|---|---|---:|---|")
        for p in v["pohyby"]:
            suma = p.get("dnu", 0) - p.get("von", 0)
            par, stav = p.get("par", ""), ""
            if par.startswith("faktura:") and par in fak:
                s, f = fak[par]
                stav = f"✅ Faktura {f['cislo']}" if abs(s - abs(suma)) < 0.01 else f"⚠️ Faktura {f['cislo']} je na {kr(s)}"
                if f.get("stav") != "zaplatená":
                    stav += " (v zozname nie je „zaplatená“!)"
            elif par in zaz:
                z = zaz[par]
                stav = f"✅ agenda {dt(z['datum'])} {z.get('kto', '')[:30]}"
                if p.get("ciastocne"):
                    stav = f"✅ čiastočná úhrada: {z.get('kto', '')[:30]} ({kr(float(z['suma']))})"
                elif abs(float(z["suma"]) - abs(sucty[par])) > 0.01:
                    stav = f"⚠️ agenda {z.get('kto', '')[:30]} je na {kr(float(z['suma']))}"
            elif par.startswith("regnskapsbilag:"):
                stav = "✅ regnskapsbilag z banky"
            elif par.startswith("vysvetlene:"):
                stav = "✅ " + par.split(":", 1)[1]
            elif par:
                stav = f"⚠️ `{par}` sa nenašlo"
            if stav.startswith("✅"):
                sparovane += 1; pouzite.add(par)
            else:
                stav = stav or "❓ " + p.get("poznamka", "chýba doklad")
                riesit.append((p, suma, stav))
            riadky.append(f"| {dt(p['datum'])} | {p['text']} | {kr(suma)} | {stav} |")

    # opačný smer: doklady zaplatené z účtu, ktoré na výpisoch nie sú
    posledny = max(v["do"] for v in d["vypisy"])
    bez_pohybu = [z for k, z in zaz.items()
                  if z.get("platba") in ("firemny_ucet", "firemna_karta") and z["datum"] <= posledny and k not in pouzite]
    vsetky = sum(len(v["pohyby"]) for v in d["vypisy"])
    out = [f"# Banka {ROK} — párovanie s dokladmi ({F['nazov']})",
           f"\n*Generuje `python3 _nastroje/banka.py {ROK}` z `banka/{ROK}.json` — ručne neupravuj.*",
           f"\nÚčet {d['ucet']} ({d['banka']}) · výpisy {len(d['vypisy'])} ({dt(d['vypisy'][0]['od'])}–{dt(posledny)}) · "
           f"pohybov {vsetky} · spárované **{sparovane}** · treba riešiť **{len(riesit)}**"]
    if chyby:
        out += ["\n## ✗ Chyby vo výpisoch"] + [f"- {c}" for c in chyby]
    else:
        out.append("\nZostatky sedia na všetkých výpisoch ✔")
    out.append("\n## Treba riešiť")
    out += [f"- {dt(p['datum'])} **{kr(s)}** — {p['text']} — {st}" for p, s, st in riesit] or ["- nič ✔"]
    if bez_pohybu:
        out.append("\n## Doklady zaplatené z účtu, ktoré na výpisoch nie sú")
        out += [f"- {dt(z['datum'])} {kr(float(z['suma']))} — {z.get('kto', '')} (`{z['zdroj']}`)" for z in bez_pohybu]
    out.append("\n## Pohyby podľa výpisov")
    out += riadky
    VYSTUP.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out[:4 + len(chyby) + len(riesit) + 3]))
    print(f"→ {VYSTUP}")
    sys.exit(1 if chyby else 0)


if __name__ == "__main__":
    main()
