#!/usr/bin/env python3
"""Výpočet drevoplynového generátora (Imbert, spádový) podľa motora.
Použitie: vypocet.py [objem_cm3 otacky hrdlo_mm pocet_trysiek]   (bez argumentov: veľkosti S, M, L)
Orientačný návrh prototypu, nie certifikovaný projekt."""
import sys
from math import pi, sqrt, log

ETA_V, T_NASAV, VZDUCH_PLYN = 0.80, 35, 1.1   # plnenie motora, °C zmesi, Nm3 vzduchu na Nm3 plynu
VYHREVNOST = 4.9 / 3.6                        # kWh/Nm3
PLYN_Z_DREVA = 2.2                            # Nm3 na kg suchého dreva
VZDUCH_DO_OHNISKA, V_TRYSKA = 0.66, 25        # Nm3/Nm3 plynu, m/s
SYPNA = 200                                   # kg/m3 klátikov

def navrh(nazov, cm3, ot, dt, n, eta):
    q = cm3/1e6 * ot/2 * 60 * ETA_V * 273/(273+T_NASAV) / (1+VZDUCH_PLYN)   # Nm3/h
    vzduch = q*VZDUCH_DO_OHNISKA*293/273/3600
    tryska = sqrt(vzduch/V_TRYSKA/n*4/pi)*1000
    horuci = q*573/273/3600                      # m3/s pri 300 °C
    chlad = q/3600*1.35*260*1.3                  # kW, +30 % na kondenzáciu
    lmtd = (285-25)/log(285/25)
    r = {"plyn Nm3/h": q, "zaťaženie hrdla Nm3/cm2h": q/(pi*(dt/10)**2/4),
         "teplo v plyne kW": q*VYHREVNOST, "elektrina kW": q*VYHREVNOST*eta,
         "drevo kg/h": q/PLYN_Z_DREVA, "drevo l/h": q/PLYN_Z_DREVA/SYPNA*1000,
         "drevo kg/kWh": q/PLYN_Z_DREVA/(q*VYHREVNOST*eta),
         "tryska vypočítaná mm": tryska, "cyklón D mm (15 m/s)": sqrt(horuci/15/0.1)*1000,
         "chladič m2": chlad*1000/(12*lmtd), "filter priemer mm (0,07 m/s)": sqrt(q*308/273/3600/0.07*4/pi)*1000}
    print(f"\n{nazov}: {cm3} cm3, {ot} ot/min, hrdlo {dt} mm, {n} trysiek")
    for k, v in r.items(): print(f"  {k:32s}{v:8.2f}")

def kontrola():
    # FAO príloha 2: 24,7 kg/h, hrdlo 93 mm; SERI 268/60: 14 kg/h, hrdlo 60 mm (maximálne hodnoty)
    for nm, kg, dt in (("FAO príklad", 24.7, 93), ("SERI 268/60 max", 14, 60), ("SERI 268/100 max", 30, 100)):
        q = kg*PLYN_Z_DREVA
        print(f"kontrola {nm}: {q:.0f} Nm3/h, zaťaženie {q/(pi*(dt/10)**2/4):.2f} Nm3/cm2h")

if len(sys.argv) > 1:
    c, o, d, n = map(float, sys.argv[1:5]); navrh("Vlastná", c, o, d, int(n), 0.18)
else:
    navrh("S", 196, 3000, 40, 3, 0.14); navrh("M", 389, 3000, 60, 5, 0.17); navrh("L", 2000, 1500, 90, 5, 0.21)
    print(); kontrola()
