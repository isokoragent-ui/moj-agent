#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════════
  ROZVAHA (súvaha) + VÝSLEDOVKA — Isokor - Skandinavia AS
═══════════════════════════════════════════════════════════════════════
PREČO: Luk chce sledovať firmu cez ROZVAHU (čo firma má a komu čo dlhuje)
k ľubovoľnému dňu — teraz aj do budúcna. Výsledovka je len orientačná
(presnú robí účtovníčka). Nič sa nezapisuje dvakrát: všetko sa skladá
z dát, ktoré už existujú.

ODKIAĽ SA ČO BERIE (jeden zdroj pre každú vec):
    banka                → <agenda>/banka/<rok>.json (výpisy; zostatok k dňu = začiatok + pohyby)
    faktúry (odberatelia)→ 02_PRACA/faktury/data/   (zaplatené = pohyb v banke s par "faktura:<č>")
    výdavky / príjmy     → <agenda>/zaznamy/        (zaplatené = pohyb v banke s par == zdroj)
    Shopify / Vipps      → záznamy s platba shopify_payments / vipps → „peniaze na ceste“,
                           kým nepríde výplata do banky
    utlegg Luk / živnosť → záznamy s platba sukromne / zaplatila_druha_firma
    MVA                  → výstup − vstup od registrácie (6. 11. 2026) − zaplatené MVA
    zvyšok               → <agenda>/rozvaha.json: otváracia súvaha, akciový kapitál,
                           ručné zápisy (zápočty), inventúra zásob, zaradenie bankových
                           pohybov do súvahy (pole "ucet" priamo v banka/<rok>.json)

ÚČTY V BANKOVOM POHYBE (pole "ucet", ak typ nie je vydavok/prijem/poplatok):
    pozicka_luk  — pôžička Lukovi (lån til aksjonær); typ prevod_luk sa sem dáva sám
    depozit      — depozit za lokál (záloha, vráti sa)
    dlh_luk      — preplatenie utleggu Lukovi
    dlh_zivnost  — vyrovnanie so živnosťou (AS jej dlhuje)
    mva          — zaplatená MVA (Skatteetaten)
    vklad_ek     — vklad do vlastného imania

POUŽITIE:
    python3 _nastroje/rozvaha.py                 # rozvaha k dnešku → reporty/ROZVAHA.md
    python3 _nastroje/rozvaha.py 2026-11-30      # rozvaha k dňu
    python3 _nastroje/rozvaha.py vysledovka      # orientačná výsledovka 1. 1. – dnes → reporty/VYSLEDOVKA.md
    python3 _nastroje/rozvaha.py vysledovka 2026-11-30

KONTROLA: Aktíva − Záväzky musí dať vlastné imanie = otváracie VI + výsledok
od 1. 1. + vklady. Keď to nesedí, raport povie o koľko (chyba v dátach).
"""
import json, sys
from collections import defaultdict
from datetime import date
import firmy
import agenda as ag

kluc, F, argv = firmy.vyber()
ag.nastav_firmu(kluc)
KOREN = F["agenda"]
CLEARING = {"shopify_payments": "Shopify Payments", "vipps": "Vipps"}
ZAVAZOK_PODLA_PLATBY = {"sukromne": "dlh_luk", "zaplatila_druha_firma": "dlh_zivnost"}
kr, dt = ag.kr, ag.dt

NAZVY = {   # slovensky — po nórsky (oppstillingsplan regnskapsloven), aby to účtovníčka hneď spoznala
    "zasoby": ("Zásoby tovaru", "Varer"),
    "odberatelia": ("Pohľadávky voči odberateľom", "Kundefordringer"),
    "na_ceste": ("Peniaze na ceste (Shopify, Vipps)", "Andre fordringer"),
    "pozicka_luk": ("Pôžička Lukovi (akcionár)", "Lån til aksjonær"),
    "depozit": ("Depozit za lokál Hovlandsveien 1", "Depositum"),
    "banka": ("Banka (účet AS)", "Bankinnskudd"),
    "akciovy_kapital": ("Akciový kapitál", "Aksjekapital"),
    "ine_vi": ("Ostatné vlastné imanie", "Annen egenkapital"),
    "dodavatelia": ("Záväzky voči dodávateľom", "Leverandørgjeld"),
    "mva": ("MVA na odvod", "Skyldige offentlige avgifter"),
    "dlh_luk": ("Dlh voči Lukovi (utlegg)", "Annen kortsiktig gjeld"),
    "dlh_zivnost": ("Dlh voči živnosti", "Annen kortsiktig gjeld"),
}
AKTIVA = ["zasoby", "odberatelia", "na_ceste", "pozicka_luk", "depozit", "banka"]
ZAVAZKY = ["dodavatelia", "mva", "dlh_luk", "dlh_zivnost"]


def nastav_rozvahy():
    p = KOREN / "rozvaha.json"
    if not p.exists():
        sys.exit(f"Chýba {p.relative_to(firmy.ROOT)} — otváracia súvaha a ručné zápisy.")
    return json.loads(p.read_text(encoding="utf-8"))


def bankove_pohyby(do):
    """(začiatočný zostatok roka, posledný známy deň, pohyby ≤ do) zo všetkých výpisov."""
    zac, posledny, out = None, None, []
    for rok in range(2026, do.year + 1):
        p = KOREN / "banka" / f"{rok}.json"
        if not p.exists():
            continue
        for v in json.loads(p.read_text(encoding="utf-8"))["vypisy"]:
            if zac is None:
                zac = (date.fromisoformat(v["od"]), float(v["zaciatok"]))
            posledny = max(posledny or date.min, date.fromisoformat(v["do"]))
            out += [p_ for p_ in v["pohyby"] if date.fromisoformat(p_["datum"]) <= do]
    return zac, posledny, out


def zostav(do):
    """Súvaha k dňu `do`. Vráti (zostatky, otvorené položky, upozornenia, kontrola)."""
    n, R = ag.nast(), nastav_rozvahy()
    od = date.fromisoformat(R["otvaracia_suvaha"]["datum"])
    S = defaultdict(float)
    for k, v in R["otvaracia_suvaha"]["polozky"].items():
        S[k] += float(v or 0)
    vi_otv = sum(S[k] for k in AKTIVA) - sum(S[k] for k in ZAVAZKY)
    otvorene = {"odberatelia": defaultdict(float), "dodavatelia": defaultdict(float)}
    popisy, pozor = {}, []

    # 1) doklady: faktúry, príjmy, výdavky
    for f in ag.faktury(od, do):
        k = f"faktura:{f['cislo']}"
        S["odberatelia"] += f["spolu"]; otvorene["odberatelia"][k] += f["spolu"]
        popisy[k] = f"Faktura {f['cislo']} · {f['kunde']['navn']} · splatná {dt(date.fromisoformat(f['forfallsdato']))}"
    platba_zdroja = {}
    for z in ag.zaznamy(od, do):
        if z["typ"] == "aktivita":
            continue
        suma, zd = float(z["suma"]), z.get("zdroj") or f"bez-zdroja:{z['datum']}:{z.get('kto', '')}"
        platba_zdroja[zd] = z.get("platba")
        popisy.setdefault(zd, f"{dt(date.fromisoformat(z['datum']))} · {z.get('kto', '')}")
        if z["typ"] == "prijem":
            if z.get("platba") in CLEARING:
                S["na_ceste"] += suma
            else:
                S["odberatelia"] += suma; otvorene["odberatelia"][zd] += suma
        else:
            ucet = ZAVAZOK_PODLA_PLATBY.get(z.get("platba"))
            if z.get("platba") in CLEARING:
                S["na_ceste"] -= suma          # poplatok strhnutý z výplaty
            elif ucet:
                S[ucet] += suma
            else:
                S["dodavatelia"] += suma; otvorene["dodavatelia"][zd] += suma

    # 2) MVA (záznamy aj faktúry; agenda ju ráta len od registrácie)
    r = ag.spocitaj(od, do, n)
    S["mva"] += r["mva_von"] - r["mva_dnu"]

    # 3) banka
    zac, posledny, pohyby = bankove_pohyby(do)
    if zac and zac[0] != od:
        pozor.append(f"Výpisy začínajú {dt(zac[0])}, otváracia súvaha je k {dt(od)} — skontroluj.")
    vklady, ciastocne = 0.0, []
    for p in pohyby:
        suma = float(p.get("dnu") or 0) - float(p.get("von") or 0)
        S["banka"] += suma
        par, typ = p.get("par", ""), p.get("typ")
        ucet = p.get("ucet") or ("pozicka_luk" if typ == "prevod_luk" else None)
        if typ in ("vydavok", "poplatok") and not p.get("ucet"):
            S["dodavatelia"] += suma; otvorene["dodavatelia"][par or "nespárované"] += suma
            if p.get("ciastocne"):
                ciastocne.append((p, par))
        elif typ == "prijem" and not p.get("ucet"):
            if platba_zdroja.get(par) in CLEARING:
                S["na_ceste"] -= suma
            else:
                S["odberatelia"] -= suma; otvorene["odberatelia"][par or "nespárované"] -= suma
        elif ucet in ("pozicka_luk", "depozit"):
            S[ucet] -= suma                      # peniaze von = pohľadávka rastie
        elif ucet in ("dlh_luk", "dlh_zivnost", "mva"):
            S[ucet] += suma                      # peniaze von = dlh klesá
        elif ucet == "vklad_ek":
            vklady += suma
        else:
            pozor.append(f"Bankový pohyb bez zaradenia do súvahy: {p['datum']} {p.get('text', '')} {kr(suma)} — doplň pole `ucet`.")
    if posledny and posledny < do:
        pozor.append(f"Banka je zapísaná len po **{dt(posledny)}** (výpis). Platby po tomto dni ešte nie sú v rozvahe "
                     f"— neuhradené faktúry dodávateľov a peniaze na ceste môžu byť už zaplatené.")

    # 4) ručné zápisy (zápočty a pod.): {"datum", "popis", "zmeny": {ucet: zmena zostatku}, "par": zdroj}
    for m in R.get("rucne_zapisy", []):
        if date.fromisoformat(m["datum"]) > do:
            continue
        for ucet, zmena in m["zmeny"].items():
            S[ucet] += float(zmena)
            if ucet in otvorene and m.get("par"):
                otvorene[ucet][m["par"]] += float(zmena)

    for p, par in ciastocne:   # čiastočná platba dodávateľovi — zvyšok musí vyrovnať ručný zápis
        if abs(otvorene["dodavatelia"].get(par, 0)) > 0.005:
            pozor.append(f"Čiastočná platba {dt(date.fromisoformat(p['datum']))} ({par}) — zostáva "
                         f"{kr(otvorene['dodavatelia'][par])}; ak bol zvyšok vyrovnaný zápočtom, zapíš ho do rozvaha.json.")

    # 5) zásoby = posledná inventúra ≤ do (len orientačne, zmena ide do výsledovky)
    inv = [z for z in R.get("inventura_zasob", []) if date.fromisoformat(z["datum"]) <= do]
    zas_otv = float(R["otvaracia_suvaha"]["polozky"].get("zasoby") or 0)
    S["zasoby"] = float(inv[-1]["suma"]) if inv else zas_otv
    zmena_zasob = S["zasoby"] - zas_otv

    aktiva = sum(S[k] for k in AKTIVA)
    zavazky = sum(S[k] for k in ZAVAZKY)
    vi = aktiva - zavazky
    ocakavane_vi = vi_otv + r["vysledok"] + zmena_zasob + vklady
    kontrola = {"vi_otv": vi_otv, "vysledok": r["vysledok"] + zmena_zasob, "vklady": vklady,
                "ocakavane": ocakavane_vi, "rozdiel": round(vi - ocakavane_vi, 2)}
    otv = {k: {d: round(s, 2) for d, s in v.items() if abs(s) > 0.005} for k, v in otvorene.items()}
    return {"S": S, "aktiva": aktiva, "zavazky": zavazky, "vi": vi, "R": R, "od": od, "do": do,
            "otvorene": otv, "popisy": popisy, "pozor": pozor, "kontrola": kontrola, "r": r,
            "banka_do": posledny, "zmena_zasob": zmena_zasob}


def riadok(k, sum_):
    sk, no = NAZVY[k]
    return f"| {sk} *({no})* | {kr(sum_)} |"


def rozvaha(do):
    X = zostav(do)
    S, R, n = X["S"], X["R"], ag.nast()
    O = zostav(X["od"]) if do > X["od"] else None   # porovnanie s otváracou súvahou
    ak = R.get("akciovy_kapital")
    L = [f"# Rozvaha k {dt(do)}", "",
         f"*{n['firma']} · súvaha (balanse) · vygenerované {dt(date.today())} · sumy v NOK*", "",
         "*Čo firma má (aktíva) a z čoho je to zaplatené (vlastné imanie + dlhy). "
         "Obe strany sa musia rovnať. Presnú ročnú súvahu robí účtovníčka — toto je priebežný stav z našich dát.*", ""]

    hlava = "| Aktíva *(Eiendeler)* | " + dt(do) + " |" + (f" {dt(X['od'])} |" if O else "")
    L += ["## Aktíva — čo firma má", "", hlava, "|---|---:|" + ("---:|" if O else "")]
    for k in AKTIVA:
        if abs(S[k]) > 0.005 or (O and abs(O["S"][k]) > 0.005):
            L.append(riadok(k, S[k]) + (f" {kr(O['S'][k])} |" if O else ""))
    L += [f"| **Aktíva spolu** | **{kr(X['aktiva'])}** |" + (f" **{kr(O['aktiva'])}** |" if O else ""), ""]

    vi_ine = X["vi"] - (ak or 0)
    L += ["## Pasíva — vlastné imanie a dlhy", "", "| Pasíva *(Egenkapital og gjeld)* | " + dt(do) + " |"
          + (f" {dt(X['od'])} |" if O else ""), "|---|---:|" + ("---:|" if O else "")]
    if ak is not None:
        L.append(riadok("akciovy_kapital", ak) + (f" {kr(ak)} |" if O else ""))
        L.append(riadok("ine_vi", vi_ine) + (f" {kr(O['vi'] - ak)} |" if O else ""))
    L.append(f"| **Vlastné imanie spolu** *(Sum egenkapital)* | **{kr(X['vi'])}** |" + (f" **{kr(O['vi'])}** |" if O else ""))
    for k in ZAVAZKY:
        if abs(S[k]) > 0.005 or (O and abs(O["S"][k]) > 0.005):
            L.append(riadok(k, S[k]) + (f" {kr(O['S'][k])} |" if O else ""))
    L.append(f"| **Krátkodobé dlhy spolu** *(Sum kortsiktig gjeld)* | **{kr(X['zavazky'])}** |" + (f" **{kr(O['zavazky'])}** |" if O else ""))
    L += [f"| **Pasíva spolu** | **{kr(X['vi'] + X['zavazky'])}** |" + (f" **{kr(O['vi'] + O['zavazky'])}** |" if O else ""), ""]

    # ukazovatele — čo z toho čítať
    likv = X["S"]["banka"] + X["S"]["na_ceste"] + X["S"]["odberatelia"]
    L += ["## Čo z toho čítať", "",
          f"- **Vlastné imanie {kr(X['vi'])}** — toľko by firme zostalo, keby všetko predala za účtovnú hodnotu a zaplatila všetky dlhy."]
    if X["zavazky"] > 0.005:
        L.append(f"- **Peniaze + čo príde čoskoro {kr(likv)} vs. krátkodobé dlhy {kr(X['zavazky'])}** — "
                 + ("pokryté ✅" if likv >= X["zavazky"] else f"⚠️ chýba {kr(X['zavazky'] - likv)} — dlhy sú vyššie než peniaze a pohľadávky"))
    if S["pozicka_luk"] > 0.005:
        L.append(f"- ⚠️ **Pôžička Lukovi {kr(S['pozicka_luk'])}** — v Nórsku sa pôžička akcionárovi zdaňuje ako dividenda; "
                 "vrátiť do 31. 12. alebo prebrať s účtovníčkou.")
    if S["depozit"] > 0.005:
        L.append(f"- Depozit {kr(S['depozit'])} je záloha, nie náklad — peniaze sa vrátia pri skončení nájmu.")
    L.append("")

    # detail: kto komu dlhuje
    for k, nadpis in (("odberatelia", "Kto dlhuje firme (neuhradené faktúry a príjmy)"),
                      ("dodavatelia", "Komu dlhuje firma (doklady bez platby vo výpise)")):
        pol = X["otvorene"][k]
        if pol:
            L += [f"## {nadpis}", "", "| Doklad | Čo | Suma |", "|---|---|---:|"]
            for d, s in sorted(pol.items(), key=lambda x: -abs(x[1])):
                L.append(f"| {d} | {X['popisy'].get(d, 'platba v banke bez dokladu v agende' if s < 0 else '')} | {kr(s)} |")
            L.append("")

    # kontrola
    K = X["kontrola"]
    L += ["## Kontrola", "",
          f"Vlastné imanie {dt(X['od'])} {kr(K['vi_otv'])} + výsledok od {dt(X['od'])} {kr(K['vysledok'])}"
          + (f" + vklady {kr(K['vklady'])}" if K["vklady"] else "") + f" = **{kr(K['ocakavane'])}** · zo súvahy **{kr(X['vi'])}** → "
          + ("✅ sedí" if abs(K["rozdiel"]) < 0.5 else f"⚠️ **nesedí o {kr(K['rozdiel'])}** — niekde je chyba v dátach"), ""]

    # treba riešiť
    poz = list(X["pozor"])
    if ak is None:
        poz.append("**Akciový kapitál nie je zapísaný** — nájdeš ho v ročnej závierke 2025 (årsregnskap) alebo v Brønnøysunde. "
                   "Kým chýba, vlastné imanie je len jedno číslo.")
    if R["otvaracia_suvaha"].get("chyba"):
        poz.append(R["otvaracia_suvaha"]["chyba"])
    if not R.get("inventura_zasob"):
        poz.append("Zásoby tovaru (Isokor produkty na sklade) nie sú inventarizované — k 31. 12. treba spočítať kusy × nákupná cena (pre ročnú závierku).")
    for t in R.get("caka", []):
        poz.append(t)
    L += ["## Treba riešiť", ""] + [f"- {x}" for x in poz] + [""]
    L += ["*Ako to vzniká: `python3 _nastroje/rozvaha.py [dátum]` — banka z výpisov, faktúry, agenda, "
          "ručné zápisy v `02_PRACA/agenda_as/rozvaha.json`.*", ""]

    out = KOREN / "reporty" / "ROZVAHA.md"
    out.write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L)); print(f"→ {out.relative_to(firmy.ROOT)}")


def vysledovka(do):
    n = ag.nast()
    X = zostav(do)
    od = X["od"]
    r = X["r"]
    kan, kat = n["kanaly_prijmov"], n["kategorie_vydavkov"]
    m_od = date(do.year, do.month, 1)
    rm = ag.spocitaj(m_od, do, n)
    L = [f"# Výsledovka {dt(od)} – {dt(do)} (orientačná)", "",
         f"*{n['firma']} · resultatregnskap · bez MVA · vygenerované {dt(date.today())} · sumy v NOK*", "",
         "*Orientačne z našich dát. Presnú výsledovku (odpisy, časové rozlíšenie, daň) robí účtovníčka.*", "",
         "## Príjmy a náklady", "", f"| | {ag.MES[do.month - 1]} {do.year} | Od {dt(od)} |", "|---|---:|---:|",
         "| **Príjmy** *(Driftsinntekter)* | | |"]
    for k in sorted(r["prijmy"], key=lambda x: -r["prijmy"][x][1]):
        L.append(f"| {kan.get(k, k).split(' — ')[0]} | {kr(rm['prijmy'].get(k, [0, 0])[1])} | {kr(r['prijmy'][k][1])} |")
    L.append(f"| **Príjmy spolu** | **{kr(rm['prijem_netto'])}** | **{kr(r['prijem_netto'])}** |")
    L.append("| **Náklady** *(Driftskostnader)* | | |")
    for k in sorted(r["vydavky"], key=lambda x: -r["vydavky"][x][1]):
        L.append(f"| {kat.get(k, {}).get('popis', k)} | {kr(rm['vydavky'].get(k, [0, 0])[1])} | {kr(r['vydavky'][k][1])} |")
    if abs(X["zmena_zasob"]) > 0.005:
        L.append(f"| Zmena stavu zásob (inventúra) | | {kr(-X['zmena_zasob'])} |")
    naklady = r["vydavok_netto"] - X["zmena_zasob"]
    vys = r["prijem_netto"] - naklady
    L += [f"| **Náklady spolu** | **{kr(rm['vydavok_netto'])}** | **{kr(naklady)}** |",
          f"| **Výsledok pred daňou** *(Resultat før skatt)* | **{kr(rm['vysledok'])}** | **{kr(vys)}** |"]
    if vys > 0:
        L.append(f"| Odhad dane 22 % *(len orientačne)* | | {kr(-vys * 0.22)} |")
        L.append(f"| **Výsledok po dani (odhad)** | | **{kr(vys * 0.78)}** |")
    L.append("")

    L += ["## Po mesiacoch", "", "| Mesiac | Príjmy | Náklady | Výsledok |", "|---|---:|---:|---:|"]
    m = date(od.year, od.month, 1)
    while m <= do:
        k = date(m.year + (m.month == 12), m.month % 12 + 1, 1)
        rr = ag.spocitaj(m, min(do, date.fromordinal(k.toordinal() - 1)), n)
        if rr["prijem_netto"] or rr["vydavok_netto"]:
            L.append(f"| {ag.MES[m.month - 1]} | {kr(rr['prijem_netto'])} | {kr(rr['vydavok_netto'])} | {kr(rr['vysledok'])} |")
        m = k
    lo = n["ciel_mesacne_cisty"][0]
    mes = max(1, (do.year - od.year) * 12 + do.month - od.month + 1)
    L += ["", f"Priemer na mesiac: **{kr(vys / mes)}** · cieľ {kr(lo)}–{kr(n['ciel_mesacne_cisty'][1])} → **{vys / mes / lo * 100:.0f} %** dolnej hranice.", "",
          "*Pozor: výsledok je pred Lukovou mzdou. Pred 6. 11. 2026 bez MVA (firma nebola registrovaná).*", ""]
    out = KOREN / "reporty" / "VYSLEDOVKA.md"
    out.write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L)); print(f"→ {out.relative_to(firmy.ROOT)}")


if __name__ == "__main__":
    a = argv[1:]
    if a and a[0] == "vysledovka":
        vysledovka(date.fromisoformat(a[1]) if len(a) > 1 else date.today())
    elif a and a[0] in ("-h", "--help"):
        print(__doc__)
    else:
        rozvaha(date.fromisoformat(a[0]) if a else date.today())
