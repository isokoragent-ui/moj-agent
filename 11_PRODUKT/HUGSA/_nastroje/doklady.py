#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════════
  DOKLADY — spoločný základ pre faktúry a dodacie listy
═══════════════════════════════════════════════════════════════════════
PREČO: faktúra aj dodací list potrebujú to isté — písmo s diakritikou
(č, ž, ø, å), zápis súm a dátumov, texty v jazyku zákazníka a DPH podľa
dátumu registrácie. Jedno miesto = jedna oprava (KÓD #1).

Nepoužíva sa samostatne — importujú ho faktura.py a dodaci_list.py.
Potrebuje knižnicu reportlab:  pip install reportlab
"""
import sys
from datetime import date
from pathlib import Path

try:
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
except ImportError:
    sys.exit("Chýba knižnica reportlab → spusti: pip install reportlab")

# písmo s diakritikou — Linux, macOS, Windows (prvé, ktoré existuje)
PISMA = [
    ("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"),
    ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
    ("/System/Library/Fonts/Supplemental/Arial.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
    ("/Library/Fonts/Arial.ttf", "/Library/Fonts/Arial Bold.ttf"),
    ("C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf"),
]
for _r, _b in PISMA:
    if Path(_r).exists() and Path(_b).exists():
        pdfmetrics.registerFont(TTFont("A", _r))
        pdfmetrics.registerFont(TTFont("AB", _b))
        break
else:
    sys.exit("Nenašlo sa písmo s diakritikou (Arial / Liberation / DejaVu). Doplň cestu do PISMA v doklady.py.")

# texty na dokladoch podľa jazyka (firma.json → jazyk_dokladov)
TEXTY = {
    "sk": {"faktura": "Faktúra", "dodavatel": "DODÁVATEĽ", "odberatel": "ODBERATEĽ",
           "datum_vystavenia": "Dátum vystavenia:", "datum_dodania": "Dátum dodania:", "splatnost": "Splatnosť:",
           "popis": "POPIS", "cena": "CENA", "mnozstvo": "MNOŽSTVO", "dph": "DPH", "suma": "SUMA",
           "bez_dph": "Spolu bez DPH", "dph_spolu": "DPH", "na_uhradu": "NA ÚHRADU",
           "pokyn": "Pri platbe uveďte číslo faktúry.", "ucet": "Účet:", "tel": "Tel.",
           "neplatca": "Nie sme platiteľ DPH.",
           "dodaci_list": "DODACÍ LIST", "cislo": "Č.", "datum": "DÁTUM", "vystavil": "VYSTAVIL",
           "dodane_na": "DODANÉ NA", "polozka": "POLOŽKA", "ks": "ks", "a": "à",
           "prevzal": "TOVAR PREVZAL", "zaplatene": "ZAPLATENÉ", "podpis": "Podpis:", "meno": "Meno (paličkovým):",
           "datum_kr": "Dátum:", "spolu": "SPOLU", "dl_sucty": ("BEZ DPH", "DPH", "SPOLU"), "pata_dl": "Podpisom odberateľ potvrdzuje prevzatie tovaru v poriadku. Faktúra bude zaslaná samostatne."},
    "no": {"faktura": "Faktura", "dodavatel": "LEVERANDØR", "odberatel": "KUNDE",
           "datum_vystavenia": "Fakturadato:", "datum_dodania": "Leveringsdato:", "splatnost": "Forfallsdato:",
           "popis": "BESKRIVELSE", "cena": "PRIS", "mnozstvo": "ANTALL", "dph": "MVA", "suma": "BELØP",
           "bez_dph": "Nettobeløp", "dph_spolu": "Merverdiavgift", "na_uhradu": "Å BETALE",
           "pokyn": "Husk å merke betalingen med fakturanummer!", "ucet": "Bankkonto:", "tel": "Tlf.",
           "neplatca": "Ikke MVA-registrert.",
           "dodaci_list": "FØLGESEDDEL", "cislo": "NR.", "datum": "DATO", "vystavil": "EKSP. AV",
           "dodane_na": "LEVERT TIL", "polozka": "SPESIFIKASJON", "ks": "stk", "a": "à",
           "prevzal": "VARENE MOTTATT", "zaplatene": "BETALT", "podpis": "Underskrift:", "meno": "Navn (blokkbokst.):",
           "datum_kr": "Dato:", "spolu": "TOTAL SUM", "dl_sucty": ("KRONER", "MVA", "TOTAL SUM"), "pata_dl": "Varene er mottatt i god stand når følgeseddelen er signert. Faktura sendes separat."},
    "en": {"faktura": "Invoice", "dodavatel": "SUPPLIER", "odberatel": "CUSTOMER",
           "datum_vystavenia": "Invoice date:", "datum_dodania": "Delivery date:", "splatnost": "Due date:",
           "popis": "DESCRIPTION", "cena": "PRICE", "mnozstvo": "QTY", "dph": "VAT", "suma": "AMOUNT",
           "bez_dph": "Net amount", "dph_spolu": "VAT", "na_uhradu": "TOTAL DUE",
           "pokyn": "Please quote the invoice number with your payment.", "ucet": "Account:", "tel": "Tel.",
           "neplatca": "Not VAT registered.",
           "dodaci_list": "DELIVERY NOTE", "cislo": "NO.", "datum": "DATE", "vystavil": "ISSUED BY",
           "dodane_na": "DELIVERED TO", "polozka": "ITEM", "ks": "pcs", "a": "@",
           "prevzal": "GOODS RECEIVED", "zaplatene": "PAID", "podpis": "Signature:", "meno": "Name (block letters):",
           "datum_kr": "Date:", "spolu": "TOTAL", "dl_sucty": ("NET", "VAT", "TOTAL"), "pata_dl": "By signing, the customer confirms the goods were received in good condition. Invoice follows separately."},
}


def texty(n):
    return TEXTY.get(n.get("jazyk_dokladov", "sk"), TEXTY["sk"])


def suma(x):
    """10 320 alebo 10 320,50 (medzera tisíce, čiarka desatiny)"""
    x = round(float(x) + 0.0, 2)
    if x == int(x):
        return f"{int(x):,}".replace(",", " ")
    return f"{x:,.2f}".replace(",", " ").replace(".", ",")


def datum(s):
    d = date.fromisoformat(s)
    return f"{d.day}. {d.month}. {d.year}"


def platca_dph(datum_dokladu, n):
    """Je firma k dátumu dokladu platiteľ DPH? (firma.json → platca_dph_od; null = nie)"""
    od = n.get("platca_dph_od")
    return bool(od) and datum_dokladu >= od


def prepocitaj_riadky(riadky, datum_dokladu, n, chyby):
    """Doplní 'suma' na riadkoch, vráti (bez_dph, dph, spolu). Chyby pridá do zoznamu."""
    bez = dph = 0.0
    for i, r in enumerate(riadky, 1):
        if not r.get("popis"):
            chyby.append(f"riadok {i}: chýba popis")
        try:
            cena, mn = float(r.get("cena", 0)), float(r.get("mnozstvo", 1))
        except Exception:
            chyby.append(f"riadok {i}: cena/mnozstvo nie je číslo"); continue
        predvolena = n.get("dph_sadzba", 0) if platca_dph(datum_dokladu, n) else 0
        r["dph"] = float(r.get("dph", predvolena)) if platca_dph(datum_dokladu, n) else 0.0
        r["suma"] = round(cena * mn, 2)
        bez += r["suma"]; dph += r["suma"] * r["dph"] / 100
    return round(bez, 2), round(dph, 2), round(bez + dph, 2)


def hlavicka_firmy(n):
    """Riadky o dodávateľovi: adresa + identifikácia (IČO/DIČ/Org.nr. … ako ich firma zadala)."""
    return [r for r in n.get("adresa", []) if r] + [r for r in n.get("identifikacia", []) if r and not r.rstrip().endswith(":")]
