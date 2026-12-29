# Tomáš Kalivoda (Česko) — dopyt na účtovníctvo s AI, Messenger

**29. 12. 2026, 15:00, jeho správa:** zaujalo ho naše riešenie účtovníctva s AI, je ochotný zaplatiť. Riešia: prijaté a vydané faktúry, reporty, podklady pre kontrolné hlásenie atď.

**Stav:** návrh odpovede pripravený, odosiela Luk (najprv v Messengeri „Prijať“). Ceny ani termíny nesľúbené.

## Návrh odpovede
Dobrý deň, Tomáš,

ďakujem za správu, som rád, že vás to zaujalo.

V krátkosti, ako to mám ja: vo firme v Nórsku mi AI agent (Claude) pripravuje faktúry a dodacie listy, zapisuje doklady a výdavky, páruje ich s objednávkami a platbami, stráži, kto nezaplatil, a robí mesačné prehľady a podklady pre účtovníčku. Všetko si pamätá v súboroch, ktoré patria firme. Nič neodošle ani nezaplatí bez môjho súhlasu.

Podobne by sa dalo nastaviť to, čo píšete:
– prijaté faktúry: agent ich prečíta z e-mailu alebo z fotky a pripraví na zaúčtovanie
– vydané faktúry: vystaví ich podľa krátkeho zadania a sleduje splatnosť
– reporty: príjmy, výdavky, DPH, nezaplatené faktúry
– kontrolné hlásenie: pripraví a skontroluje podklady, podanie ostáva na vás alebo na účtovníčke

Úprimne, české prostredie som zatiaľ nenastavoval, takže by sme začali menšou skúškou na pár dokladoch. Záleží hlavne na tom, aký program používate. Fakturoid má na AI vlastné oficiálne napojenie, pre Pohodu a ABRA Flexi existujú riešenia od iných vývojárov, tie by som najprv overil. Neskôr sa dá pridať napríklad pošta, kalendár alebo sledovanie zákaziek.

Napíšte mi, prosím:
1. V akom programe dnes fakturujete a účtujete?
2. Koľko prijatých a vydaných faktúr máte približne za mesiac?
3. Čo vám dnes zaberá najviac času?

Podľa toho vám navrhnem, čím začať a čo by to obnášalo. Nezáväzne, samozrejme.

S pozdravom
Lukas

## Podklady: české systémy (vyhľadané 29. 12. 2026, nič nevyskúšané)
| Systém | Napojenie na Claude |
|---|---|
| Fakturoid | oficiálny MCP od 4/2026, `https://app.fakturoid.cz/mcp/v1/`, faktúry, náklady, kontakty, účty; bez API kľúčov — https://www.fakturoid.cz/podpora/automatizace/mcp-server |
| Pohoda | nájdené len komunitné MCP cez mServer (Windows, Pohoda musí bežať) — https://mcpservers.org/servers/dg/pohoda-mcp |
| ABRA Flexi | nájdené len komunitné MCP (VitexSoftware) — https://pypi.org/project/abraflexi-mcp-server |
| iDoklad, Money S3 | oficiálne MCP sa nenašlo; overiť, ak ich používa |

- **Kontrolné hlásenie:** podáva sa len elektronicky (XML cez EPO alebo dátová schránka), do 25 dní po období. **Od 1. 1. 2027 sa podľa DAUC mení vykazovanie niektorých údajov aj XML**; iný zdroj hovorí, že zákon sa nemení → overiť na Finančnej správe ČR pred nastavením: https://www.dauc.cz/aktuality/2223/informace-ke-zmenam-ve-vykazovani-udaju-v-kontrolnim-hlaseni-od-1-1-2027
- **Povinná e-fakturácia:** v Česku podľa MF až 2030 (Slovensko od 1. 1. 2027).
- **HUGSA dnes:** faktúry, dodacie listy, klienti, raporty hotové (sk/no/en). **Chýba:** čeština na dokladoch, výstup pre kontrolné hlásenie, skúška na cudzej firme.
