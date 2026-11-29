# Firmy — jeden priečinok na firmu

Založí ich agent v `/nastav` (fáza 3): `python3 _nastroje/firmy.py nova <kľúč>`.
V každom je `firma.json` (údaje na doklady, DPH, mena, jazyk dokladov), klienti, faktúry,
dodacie listy, agenda a `DOKUMENTY.md` (čo firma nahrala a kam to agent spracoval).

Viac firiem = viac priečinkov. Nástroje sa vtedy pýtajú `--firma <kľúč>` — nikdy sa nemiešajú.
