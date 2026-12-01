#!/usr/bin/env python3
# Statusrapport for regnskapsfører — Isokor-Skandinavia AS (generert 01.12.2026)
import json, glob, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = sys.argv[1]
OUT = sys.argv[2]
LIB = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("A", LIB + "LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("AB", LIB + "LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("AI", LIB + "LiberationSans-Italic.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("A", normal="A", bold="AB", italic="AI", boldItalic="AB")

H1 = ParagraphStyle("h1", fontName="AB", fontSize=17, leading=21, spaceAfter=4)
H2 = ParagraphStyle("h2", fontName="AB", fontSize=12.5, leading=16, spaceBefore=12, spaceAfter=5)
P = ParagraphStyle("p", fontName="A", fontSize=9.5, leading=12.5)
PS = ParagraphStyle("ps", fontName="A", fontSize=8.5, leading=11, textColor=colors.HexColor("#444444"))
TC = ParagraphStyle("tc", fontName="A", fontSize=8.5, leading=10.5)


def kr(x):
    s = f"{abs(x):,.2f}".replace(",", " ").replace(".", ",")
    return ("−" if x < -0.0001 else "") + s


def d(s):
    return f"{s[8:10]}.{s[5:7]}.{s[:4]}"


def tab(rows, widths, num_cols=(), bold_last=False, header=True, wrap=()):
    data = [[Paragraph(str(c), TC) if isinstance(c, str) and (len(c) > 28 or (j in wrap and k > 0)) else c for j, c in enumerate(r)] for k, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    st = [("FONT", (0, 0), (-1, -1), "A", 8.5), ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("LINEBELOW", (0, 0), (-1, 0), 0.6, colors.black),
          ("TOPPADDING", (0, 0), (-1, -1), 2.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
          ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3)]
    if header:
        st += [("FONT", (0, 0), (-1, 0), "AB", 8.5), ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#ECECEC"))]
    for c in num_cols:
        st.append(("ALIGN", (c, 0), (c, -1), "RIGHT"))
    if bold_last:
        st += [("FONT", (0, -1), (-1, -1), "AB", 8.5), ("LINEABOVE", (0, -1), (-1, -1), 0.6, colors.black)]
    for i in range(1, len(data)):
        if i % 2 == 0 and not (bold_last and i == len(data) - 1):
            st.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F7F7F7")))
    t.setStyle(TableStyle(st))
    return t


# ---------- data
fak = {}
for p in glob.glob(ROOT + "/02_PRACA/faktury/data/*.json"):
    f = json.load(open(p))
    netto = sum(l["pris"] * l.get("antall", 1) for l in f["linjer"])
    mva = sum(l["pris"] * l.get("antall", 1) * l.get("mva", 0) / 100 for l in f["linjer"])
    f["_netto"], f["_mva"] = netto, mva
    fak[f["cislo"]] = f
banka = json.load(open(ROOT + "/02_PRACA/agenda_as/banka/2026.json"))
zaz = []
for p in sorted(glob.glob(ROOT + "/02_PRACA/agenda_as/zaznamy/2026-*.json")):
    zaz += json.load(open(p))["zaznamy"]
vipps = json.load(open(ROOT + "/02_PRACA/agenda_as/vipps/transakcie_2026.json"))["transakcie"]

betalt = {16: "20.07.2026", 17: "26.07.2026", 18: "05.10.2026", 19: "05.10.2026"}

# norske tekster for bankbevegelser (samme rekkefølge som banka/2026.json)
BANK_NO = [
    ("Overføring til aksjonærs private konto 2938.13.04599", "Lån til aksjonær"),
    ("Overføring til aksjonærs private konto 2938.13.04599", "Lån til aksjonær"),
    ("Registerenheten i Brønnøysund", "Gebyr navneendring (bilag fra 2025)"),
    ("Bankgebyr – Mobilgiro m/kid", "Regnskapsbilag bank 02/2026"),
    ("Innskudd i automat, Vegårshei", "Kontanter fra aksjonær – nedbetaling lån"),
    ("Amili Collection AS", "RVO-avgift, faktura 924994"),
    ("Bankgebyr – innskudd i automat", "Regnskapsbilag bank 03–06/2026"),
    ("Bankgebyr – Mobilgiro m/kid", "Regnskapsbilag bank 03–06/2026"),
    ("Fra Audun Olimstad", "Faktura 16"),
    ("Fra Svein Oddvar Nordberg", "Faktura 17"),
    ("Minibank Vegårshei – kontantuttak", "Kontanter til aksjonær – lån"),
    ("Fra Lukas Hric", "Nedbetaling aksjonærlån"),
    ("Til 2821.58.08973 (Dølemomarknaden)", "Faktura 1291, stand på marked"),
    ("Vipps utbetaling, Vippsnr 1141880 (kasse)", "Vipps salgsrapport"),
    ("Vipps utbetaling, Vippsnr 1141880 (kasse)", "Vipps salgsrapport"),
    ("Bankgebyr – Mobilgiro m/meld", "Regnskapsbilag bank 08/2026"),
    ("Vipps utbetaling, Vippsnr 1141880 (kasse)", "Vipps salgsrapport"),
    ("Vipps utbetaling, Vippsnr 1141880 (kasse)", "Vipps salgsrapport"),
    ("Vipps utbetaling, Vippsnr 1141880 (kasse)", "Vipps salgsrapport"),
    ("Vipps utbetaling, Vippsnr 1141874 (nettbutikk)", "Nettbutikkordre 199 kr via Vipps"),
    ("Fra Lene Øglænd", "Faktura 19"),
    ("Fra Lene Øglænd", "Faktura 18"),
    ("Til 2938.13.10130 (Lukas Hric Liten Husservice)", "Delbetaling ENK-faktura 528"),
    ("Til Evry Card Services AS", "Faktura 7648558 (HMS-kort)"),
    ("Kort *2133 – Anthropic (Claude)", "Faktura Anthropic 10/2026"),
    ("Vipps utbetaling, Vippsnr 1141880 (kasse)", "Vipps salgsrapport"),
    ("Vipps utbetaling, Vippsnr 62769 (Boligmesse)", "Salg på Boligmesse"),
    ("Bankgebyr – årspris kort", "Regnskapsbilag bank 10/2026"),
    ("Bankgebyr – Mobilgiro m/kid", "Regnskapsbilag bank 10/2026"),
    ("Bankgebyr – Mobilgiro m/meld", "Regnskapsbilag bank 10/2026"),
    ("Bankgebyr – Visa varekjøp", "Regnskapsbilag bank 10/2026"),
]
pohyby = [p for v in banka["vypisy"] for p in v["pohyby"]]
assert len(pohyby) == len(BANK_NO), (len(pohyby), len(BANK_NO))

# norske tekster for kostnader (nøkkel = zdroj)
KOST_NO = {
    "brreg:580923": "Gebyr navneendring (Brønnøysundregistrene)",
    "regnskapsbilag:2026-02": "Bankgebyr 02/2026",
    "faktura:RVO-924994": "RVO-avgift bygg og anlegg 2026 (Amili Collection)",
    "regnskapsbilag:2026-06": "Bankgebyr 03–06/2026",
    "faktura:Dolemomarknaden-1291": "Stand på Dølemomarknaden (4 m)",
    "faktura:zivnost-528": "Faktura 528 fra Lukas Hric Liten Husservice – rengjøringstjenester",
    "regnskapsbilag:2026-08": "Bankgebyr 08/2026",
    "faktura:Evry-7648558": "HMS-kort (renholdskort), EVRY/Tieto",
    "faktura:Anthropic-2245-7476": "Anthropic – Claude abonnement 10/2026",
    "regnskapsbilag:2026-10": "Bankgebyr 10/2026 (inkl. årspris kort 300)",
    "faktura:VegarsheiEiendom-184820055": "Husleie/felleskost. Hovlandsveien 1, nov. (Vegårshei Eiendom 1 AS)",
    "faktura:PostNord-4189389": "Frakt PostNord",
    "faktura:Shopify-617644565": "Shopify abonnement + apper",
    "blocek:JYSK-0052-2514": "Skrivebord – butikk/verksted Myra (JYSK)",
    "blocek:Megaflis-0000P11002000230563": "Dekorfolie og blader – butikk Myra (Megaflis)",
    "blocek:JYSK-0107-1301": "2 skrivebord – butikk/verksted Myra (JYSK)",
    "blocek:JYSK-0057-5442": "3 skrivebord – butikk/verksted Myra (JYSK)",
    "blocek:JYSK-0052-7201": "Dørmatte og gardiner – butikk Myra (JYSK)",
    "blocek:Megaflis-0000P11002000231957": "2 skrutrekkersett Bahco (Megaflis)",
    "faktura:Anthropic-2694-1680-5031": "Anthropic – Claude abonnement 11/2026",
    "blocek:NorEngros-45140100345485": "Pappkrus, servietter, tørkepapir – butikk Myra (NorEngros)",
    "blocek:JULA-63307-472323": "2 hyller + kaffetrakter – butikk/verksted Myra (JULA)",
    "faktura:PostNord-4253856": "Frakt PostNord",
    "faktura:PostNord-4258483": "Frakt PostNord",
    "faktura:PostNord-4271469": "Frakt PostNord",
    "faktura:PostNord-4271491": "Frakt PostNord",
}
BETALING = {"firemny_ucet": "Bankkonto AS", "firemna_karta": "Kort AS", "sukromne": "Privat (utlegg)",
            "zaplatila_druha_firma": "Kort ENK (Visa *6155)"}

# ---------- dokument
story = []
story.append(Paragraph("Statusrapport til regnskapsfører", H1))
story.append(Paragraph("<b>Isokor-Skandinavia AS</b> · Org.nr. 922 112 975 MVA · Nærestadveien 1, 4985 Vegårshei", P))
story.append(Paragraph("Periode: 01.01.2026 – 30.11.2026 (bankkonto t.o.m. 31.10.2026) · Utarbeidet 01.12.2026", P))
story.append(Spacer(1, 4))
story.append(Paragraph("Rapporten er et grunnlag for regnskapsføringen. Alle tall er hentet fra bilag, kontoutskrifter og Vipps; "
                       "originale papirbilag leveres separat. MVA-registrert fra <b>06.11.2026</b>.", PS))

# 1 Sammendrag
oms_for = sum(fak[n]["_netto"] for n in (16, 17, 18, 19, 22))
vipps_for = sum(t["suma"] for t in vipps if t["datum"] < "2026-11-06")
vipps_etter = sum(t["suma"] for t in vipps if t["datum"] >= "2026-11-06")
oms_tot = oms_for + vipps_for + 149 + 199
story.append(Paragraph("1. Sammendrag", H2))
story.append(tab([
    ["Punkt", "Beløp (kr)"],
    ["Omsetning før MVA-registrering (06.11.2025–05.11.2026)", kr(oms_tot)],
    ["Utestående kundefordringer (faktura 20, 21, 22)", kr(sum(fak[n]["_netto"] + fak[n]["_mva"] for n in (20, 21, 22)))],
    ["Saldo bankkonto 2907.31.44580 per 31.10.2026", kr(banka["vypisy"][-1]["koniec"])],
    ["Lån til aksjonær per 31.10.2026 (se pkt. 7)", kr(25500)],
    ["Utlegg aksjonær – AS skylder Lukas Hric", kr(940)],
    ["AS skylder Lukas Hric Liten Husservice (Shopify betalt med ENK-kort)", kr(530.93)],
], [125 * mm, 45 * mm], num_cols=(1,)))

# 2 Utgående fakturaer
story.append(Paragraph("2. Utgående fakturaer 2026", H2))
rows = [["Nr.", "Fakturadato", "Forfall", "Kunde", "Ekskl. MVA", "MVA", "Totalt", "Status"]]
for n in sorted(fak):
    f = fak[n]
    st = f"Betalt {betalt[n]}" if n in betalt else "Ubetalt / ikke kontrollert"
    rows.append([str(n), d(f["fakturadato"]), d(f["forfallsdato"]), f["kunde"]["navn"], kr(f["_netto"]), kr(f["_mva"]),
                 kr(f["_netto"] + f["_mva"]), st])
rows.append(["", "", "", "Sum", kr(sum(f["_netto"] for f in fak.values())), kr(sum(f["_mva"] for f in fak.values())),
             kr(sum(f["_netto"] + f["_mva"] for f in fak.values())), ""])
story.append(tab(rows, [9 * mm, 19 * mm, 19 * mm, 34 * mm, 20 * mm, 15 * mm, 20 * mm, 34 * mm], num_cols=(4, 5, 6), bold_last=True))
story.append(Spacer(1, 3))
story.append(Paragraph("Faktura 16–19 og 22 er uten MVA (før registrering). Faktura 20 og 21 med 25 % MVA. "
                       "<b>Faktura 22</b> ble skrevet ut med feil nummer (19) og rettet for hånd til 22; fakturadato 04.11.2026 som på fakturaen, "
                       "registrert i vårt system 01.12.2026. Neste fakturanummer er 23.", PS))

# 3 Vipps
story.append(Paragraph("3. Salg via Vipps", H2))
story.append(tab([
    ["Salgssted", "Periode", "Brutto salg (kr)", "MVA (kr)", "Merknad"],
    ["Vipps kasse (Vippsnr 1141880 + kort)", "22.08–25.10.2026", kr(vipps_for), "0,00", "12 betalte transaksjoner, før MVA-reg."],
    ["Vipps kasse (Vippsnr 1141880 + kort)", "16.11.2026", kr(vipps_etter), kr(round(vipps_etter / 5, 2)), "3 transaksjoner, 25 % MVA inkl."],
    ["Boligmesse (Vippsnr 62769)", "27.10.2026", "149,00", "0,00", "Utbetalt 146,39 (etter gebyr)"],
    ["Nettbutikk via Vipps (Vippsnr 1141874)", "09.2026", "199,00", "0,00", "Utbetalt 192,05 (etter gebyr)"],
], [52 * mm, 28 * mm, 26 * mm, 18 * mm, 46 * mm], num_cols=(2, 3)))
story.append(Spacer(1, 3))
story.append(Paragraph("Kassesalget er dokumentert i vedlagt «Salgsrapport – Vipps kasse» (kun betalte transaksjoner; avbrutte er utelatt). "
                       "Totalen 5 487,10 kr stemmer med Vipps produktrapport 01.06–30.11.2026. Merk: produktrapporten fordeler MVA etter "
                       "produktinnstilling, ikke dato – fordelingen før/etter 06.11 er derfor tatt fra transaksjonslisten. "
                       "Vipps utbetaler netto etter gebyr; gebyrene (ca. 1,75 %) er ikke bokført separat.", PS))

# 4 Omsetning før MVA
story.append(Paragraph("4. Omsetning siste 12 mnd. før MVA-registrering (06.11.2025 – 05.11.2026)", H2))
story.append(tab([
    ["Post", "Beløp (kr)"],
    ["Faktura 16, 17, 18, 19", kr(sum(fak[n]["_netto"] for n in (16, 17, 18, 19)))],
    ["Faktura 22 (04.11.2026)", kr(fak[22]["_netto"])],
    ["Vipps kasse", kr(vipps_for)],
    ["Boligmesse (Vipps)", "149,00"],
    ["Nettbutikk via Vipps (til AS-konto)", "199,00"],
    ["Sum", kr(oms_tot)],
], [125 * mm, 45 * mm], num_cols=(1,), bold_last=True))
story.append(Spacer(1, 3))
story.append(Paragraph("Øvrig nettbutikksalg (Shopify Payments) før 06.11.2026 ble utbetalt til konto 2938.13.10130 og tilhører "
                       "Lukas Hric Liten Husservice (ENK). Utbetalingskonto i Shopify endret til AS 10.11.2026.", PS))

# 5 Bank
story.append(Paragraph("5. Bankkonto 2907.31.44580 (Agder Sparebank) – januar–oktober 2026", H2))
srows = [["Kontoutskrift", "Periode", "Inngående saldo", "Utgående saldo"]]
for v in banka["vypisy"]:
    srows.append([f"Nr. {v['nr']}", f"{d(v['od'])}–{d(v['do'])}", kr(v["zaciatok"]), kr(v["koniec"])])
story.append(tab(srows, [30 * mm, 50 * mm, 40 * mm, 40 * mm], num_cols=(2, 3)))
story.append(Spacer(1, 4))
story.append(Paragraph("Alle 31 bevegelser er avstemt mot bilag eller forklaring. Saldo kontrollert mot hver kontoutskrift.", PS))
story.append(Spacer(1, 4))
brows = [["Bokført", "Forklaring", "Ut", "Inn", "Bilag / forklaring"]]
for p, (txt, bil) in zip(pohyby, BANK_NO):
    brows.append([d(p["datum"]), txt, kr(p["von"]) if p.get("von") else "", kr(p["dnu"]) if p.get("dnu") else "", bil])
brows.append(["", "Sum jan–okt", kr(sum(p.get("von", 0) for p in pohyby)), kr(sum(p.get("dnu", 0) for p in pohyby)), ""])
story.append(tab(brows, [18 * mm, 62 * mm, 20 * mm, 20 * mm, 50 * mm], num_cols=(2, 3), bold_last=True))

# 6 Kostnader
story.append(Paragraph("6. Kostnader 2026 (registrerte bilag)", H2))
krows = [["Dato", "Leverandør", "Hva", "Beløp inkl. MVA", "MVA-sats", "Betalt med", "Bilag"]]
tot = 0
for z in zaz:
    if z["typ"] != "vydavok":
        continue
    tot += float(z["suma"])
    krows.append([d(z["datum"]), z["kto"].split(" (")[0].split(" –")[0], KOST_NO.get(z.get("zdroj"), z.get("zdroj", "")),
                  kr(float(z["suma"])), f"{z.get('mva', 0)} %", BETALING.get(z.get("platba"), z.get("platba", "")),
                  "Ja" if z.get("doklad") else "Nei"])
krows.append(["", "", "Sum", kr(tot), "", "", ""])
story.append(tab(krows, [17 * mm, 31 * mm, 52 * mm, 21 * mm, 14 * mm, 27 * mm, 12 * mm], num_cols=(3,), bold_last=True, wrap=(1, 5)))
story.append(Spacer(1, 3))
story.append(Paragraph("MVA-sats viser satsen på bilaget. For kjøp før 06.11.2026 er det ikke beregnet fradrag for inngående MVA "
                       "(gjelder også husleie 04.11.2026 med MVA 262,50 – vurderes av regnskapsfører).", PS))

# 7 Mellomværende
story.append(KeepTogether([Paragraph("7. Mellomværende mellom AS, aksjonær og ENK", H2), tab([
    ["Lån til aksjonær Lukas Hric", "Dato", "Beløp (kr)"],
    ["Overført til privat konto", "07.01.2026", "37 000,00".replace("37 000,00", kr(25000))],
    ["Overført til privat konto", "26.01.2026", kr(12000)],
    ["Kontanter inn på konto (nedbetaling)", "06.06.2026", kr(-500)],
    ["Kontantuttak minibank", "07.08.2026", kr(2000)],
    ["Innbetalt fra aksjonær (nedbetaling)", "12.08.2026", kr(-1000)],
    ["Motregnet restbeløp ENK-faktura 528", "—", kr(-12000)],
    ["Saldo lån til aksjonær per 31.10.2026", "", kr(25500)],
], [105 * mm, 30 * mm, 35 * mm], num_cols=(2,), bold_last=True)]))
story.append(Spacer(1, 5))
story.append(tab([
    ["Faktura 528 fra Lukas Hric Liten Husservice (ENK) til AS", "Beløp (kr)"],
    ["Fakturadato 25.08.2026, rengjøringstjenester 41 600 + MVA 10 400", kr(52000)],
    ["Betalt fra AS-konto 12.10.2026", kr(-40000)],
    ["Restbeløp – motregnet mot lån til aksjonær (avtalt med aksjonær)", kr(-12000)],
    ["Rest", "0,00"],
], [135 * mm, 35 * mm], num_cols=(1,), bold_last=True))
story.append(Spacer(1, 5))
story.append(tab([
    ["Andre mellomværender (ikke oppgjort)", "Beløp (kr)"],
    ["Utlegg aksjonær (PostNord 04.11, Megaflis 09.11 og 16.11) – AS skylder Lukas Hric", kr(940)],
    ["Shopify 06.11.2026 betalt med ENK-kort – AS skylder ENK", kr(530.93)],
], [135 * mm, 35 * mm], num_cols=(1,)))

# 8 MVA nov–des
inng = sum(float(z["suma"]) / 5 for z in zaz if z["typ"] == "vydavok" and z["datum"] >= "2026-11-06" and z.get("mva") == 25)
story.append(Paragraph("8. MVA-termin 6/2026 (november–desember) – foreløpig per 30.11.2026", H2))
story.append(tab([
    ["Post", "Beløp (kr)"],
    ["Utgående MVA faktura 20 og 21", kr(fak[20]["_mva"] + fak[21]["_mva"])],
    ["Utgående MVA Vipps kasse 16.11.2026", kr(round(vipps_etter / 5, 2))],
    ["Inngående MVA på kjøp fra 06.11.2026 (bilag i pkt. 6)", kr(-inng)],
    ["Foreløpig MVA å betale", kr(fak[20]["_mva"] + fak[21]["_mva"] + round(vipps_etter / 5, 2) - inng)],
], [125 * mm, 45 * mm], num_cols=(1,), bold_last=True))
story.append(Spacer(1, 3))
story.append(Paragraph("Ikke med: Shopify og Anthropic (utenlandske tjenester – snudd avregning), nettbutikkordre etter 06.11, "
                       "kjøp og salg i desember. Kontoutskrift for november er ikke mottatt ennå.", PS))

# 9 Kjørebok
story.append(Paragraph("9. Kjørebok (privat bil i tjeneste for AS)", H2))
story.append(Paragraph("November 2026: 4 turer, 536 km (Arendal 3 × 108 km, Stathelle/Larvik 212 km) – innkjøp av inventar til butikk/verksted på Myra.", P))

# 10 Merknader
story.append(Paragraph("10. Merknader og spørsmål til regnskapsfører", H2))
for i, t in enumerate([
    "<b>Lån til aksjonær 25 500 kr.</b> Aksjonæren planlegger å tilbakebetale innen 31.12.2026. Ber om vurdering av "
    "skatteloven § 10-11 (2) (lån til personlig aksjonær behandles som utbytte) og aksjeloven § 8-7.",
    "<b>ENK-faktura 528 (52 000 kr)</b> til AS og motregning av restbeløp 12 000 kr mot aksjonærlånet – ber om bekreftelse på behandlingen. "
    "AS var ikke MVA-registrert 25.08.2026, så MVA 10 400 kr er ikke fradragsført.",
    "<b>Faktura 22</b> (04.11.2026, 5 200 kr) – trykket med feil nummer 19, rettet for hånd til 22. Betaling ikke kontrollert ennå.",
    "<b>Faktura 20 og 21</b> forfalt 29.11.2026, ikke betalt per 01.12.2026.",
    "<b>Vipps</b> utbetaler netto etter gebyr. Brutto salg er ført i pkt. 3; gebyr kan eventuelt bokføres separat.",
    "<b>Husleie 04.11.2026</b> (faktura 184820055) har MVA 262,50 kr, men er datert før registreringen 06.11.",
    "<b>Utenlandske tjenester</b> (Shopify, Anthropic) – snudd avregning MVA fra 06.11.2026.",
    "<b>Kontoutskrift november</b> ettersendes. Bilag for desember leveres ved terminslutt.",
], 1):
    story.append(Paragraph(f"{i}. {t}", P))
    story.append(Spacer(1, 2.5))

# 11 Vedlegg
story.append(Paragraph("11. Vedlegg (papir)", H2))
for t in ["Kontoutskrifter nr. 1–7 (jan–okt 2026) med regnskapsbilag for bankgebyr",
          "Utgående fakturaer 16–22", "Faktura 528 fra Lukas Hric Liten Husservice",
          "Salgsrapport – Vipps kasse 01.08–30.11.2026", "Inngående bilag i pkt. 6 (kvitteringer og fakturaer)",
          "Kjørebok november 2026"]:
    story.append(Paragraph("• " + t, P))


def footer(c, doc):
    c.saveState()
    c.setFont("A", 7.5)
    c.setFillGray(0.4)
    c.drawString(18 * mm, 10 * mm, "Isokor-Skandinavia AS · Org.nr. 922 112 975 MVA · Statusrapport til regnskapsfører 01.12.2026")
    c.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Side {doc.page}")
    c.restoreState()


doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=17 * mm,
                        title="Statusrapport til regnskapsfører – Isokor-Skandinavia AS", author="Isokor-Skandinavia AS")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUT, "oms_for", round(oms_tot, 2), "kost", round(tot, 2), "inng", round(inng, 2))
