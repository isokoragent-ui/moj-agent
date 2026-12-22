#!/usr/bin/env python3
"""Prehľad ciest domov ↔ Myra (NÁVRH, nie kniha jázd) → PDF pre Luka a účtovníčku.

    python3 02_PRACA/kjorebok/navrh/myra_prehlad.py [km jedným smerom]

Potvrdené jazdy sa až potom prepíšu do jazdy/RRRR-MM.json (AS), nie odtiaľto.
"""
import sys
from datetime import date, timedelta
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

for n, f in (("DV", "DejaVuSans"), ("DVB", "DejaVuSans-Bold")):
    pdfmetrics.registerFont(TTFont(n, f"/usr/share/fonts/truetype/dejavu/{f}.ttf"))
KM = float(sys.argv[1].replace(",", ".")) if len(sys.argv) > 1 else None
OD, DO = date(2026, 11, 2), date(2026, 12, 22)
DNI = ["man / po", "tir / ut", "ons / st", "tor / št", "fre / pi", "lør / so"]
P = "PostNord-kvittering (e-shop)"
DOKLAD = {  # čo máme v agende AS a v knihe jázd
    (11, 4): P, (11, 9): "I kjøreboken: Arendal 108 km", (11, 11): "I kjøreboken: Stathelle–Larvik 212 km",
    (11, 13): "I kjøreboken: Arendal 108 km", (11, 16): "I kjøreboken: Arendal 108 km · Vipps-salg i kassen",
    (11, 20): "Kvitteringer Jula + NorEngros Arendal – tur IKKE i kjøreboken",
    (11, 24): P, (11, 25): P, (11, 28): P + " ×2", (12, 2): P + " ×2", (12, 3): P, (12, 7): P, (12, 8): P,
    (12, 10): P + " ×2", (12, 15): P, (12, 17): P, (12, 21): "I kjøreboken: Sandefjord 266 km"}
N = ParagraphStyle("n", fontName="DV", fontSize=8.5, leading=12)
M = ParagraphStyle("m", parent=N, fontSize=7.5, leading=9.5)
H = ParagraphStyle("h", parent=N, fontName="DVB", fontSize=15, leading=20)
HL = ParagraphStyle("hl", parent=M, fontName="DVB", textColor=colors.white)
rows = [[Paragraph(t, HL) for t in ("Dato", "Dag / deň", "Turer t/r<br/>cesty tam a späť", "Km",
         "Hva ble fraktet<br/>čo sa viezlo", "For hvem / pre koho", "Dokumentasjon vi har / čo máme doložené")]]
styl, d, dni = [], OD, 0
while d <= DO:
    if d.weekday() == 6:
        d += timedelta(1); continue
    if d.weekday() == 0:
        styl.append(("LINEABOVE", (0, len(rows)), (-1, len(rows)), 1.2, colors.HexColor("#2f5d3a")))
    if d.weekday() == 5:
        styl.append(("BACKGROUND", (0, len(rows)), (-1, len(rows)), colors.HexColor("#eef3ee")))
    rows.append([f"{d:%d.%m.%Y}", DNI[d.weekday()], "☐ 0   ☐ 1   ☐ 2", "", "",
                 "☐ Isokor  ☐ Skredderst.  ☐ uten last", Paragraph(DOKLAD.get((d.month, d.day), ""), M)])
    dni += 1; d += timedelta(1)
t = Table(rows, colWidths=[x*mm for x in (21, 19, 33, 15, 58, 62, 65)], repeatRows=1)
t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "DV", 7.5), ("GRID", (0, 0), (-1, -1), .4, colors.grey),
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2f5d3a")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")] + styl))
km = f"{KM:g} km én vei, {2*KM:g} km tur/retur" if KM else "________ km én vei / jedným smerom"
uvod = [Paragraph("UTKAST – kjøring hjem ↔ Myra, 2.11.–22.12.2026", H),
    Paragraph("Isokor Skandinavia AS · Sjåfør: Lukas Hric · Privat bil DL 61036 · Avstand: " + km, N), Spacer(1, 2*mm),
    Paragraph("<b>Ikke en ferdig kjørebok.</b> Turene er oppgitt fra hukommelsen og må bekreftes dag for dag. "
        "Oppgitt mønster: 1 tur/retur hver dag man–lør, og 2 turer 3 dager i uken. "
        "Kvitteringene viser aktivitet den dagen, ikke at turen til Myra ble kjørt.".replace("<b>", '<font name="DVB">').replace("</b>", "</font>"), N),
    Paragraph("Návrh, nie hotová kniha jázd. Zaškrtni počet ciest, čo si viezol a pre koho. Čo si nepamätáš, nechaj prázdne.", N),
    Spacer(1, 2*mm),
    Paragraph('<font name="DVB">Bakgrunn:</font> Verksted, butikk og Isokor-lager ble flyttet hjemmefra. Hjemme er hovedverkstedet '
        "med de store industrimaskinene (Skredderstuen). På Myra er butikk, et lite verksted og lager for Isokor-produkter. "
        "Varer og oppdrag fraktes mellom stedene.", N),
    Paragraph('<font name="DVB">Spørsmål til regnskapsfører:</font> 1) Er turene yrkesreise eller arbeidsreise (FSFIN § 6-44-13)? '
        "2) Hva gjelder for dager uten last? 3) Hvordan deles turer som gjelder både Isokor og Skredderstuen? "
        "4) Kan Skredderstuen dekke kjøring som Lukas gjør?", N), Spacer(1, 4*mm)]
ut = Path(__file__).with_name("Myra_prehlad_2026-11-02_2026-12-22.pdf")
def cislo(c, doc):
    c.setFont("DV", 7); c.drawRightString(285*mm, 6*mm, f"UTKAST · side {doc.page}")
SimpleDocTemplate(str(ut), pagesize=landscape(A4), leftMargin=12*mm, rightMargin=12*mm, topMargin=11*mm,
    bottomMargin=11*mm, title="Utkast – kjøring hjem–Myra").build(uvod + [t], onFirstPage=cislo, onLaterPages=cislo)
print(dni, "dní →", ut)
