# Schéma: AI chat na Shopify e-shope (Inbox agent + Kunnskapsbase)

*Prvýkrát hotové: 2026-11-29 (Isokor, Luk klikal, agent viedol po jednom kroku a overoval cez API).*

## Kroky
1. **Inbox → Agent → Rediger → Persona:** Shopify ju vygeneruje sám — prepísať: odstrániť všeobecné tvrdenia,
   pridať „čo nikdy nesľubovať“ a „kedy odovzdať človeku“ (vzor `02_PRACA/inbox_agent/PERSONA_NO.md`). Lagre.
2. **Agentisk → Kunnskapsbase** (NIE stará appka Knowledge Base — končí 15. 1. 2027):
   - Om (Beskrivelse, Målgruppe): prepísať vlastnými faktami → Publiser.
   - Tagy, ktoré sa nedajú upraviť a sú zavádzajúce (napr. „Effekt uten kjemikalier“) → **nechať nepublikované**.
   - Frakt / Retur / Vilkår idú z politík obchodu → najprv opraviť politiky (Innstillinger → Retningslinjer).
   - Ytterligere fakta → Legg til faktum (služby, B2B) → Lagre → Publiser.
   - „Be om ny skanning“ po zmene politík (trvá až 48 h).
3. **Inbox → Innhent kundeinformasjon → „Krev navn og e-post“** (inak sa chat bez konta nezačne).
4. **Inbox → Legg til i tema** → otvorí sa Sidekick, zladí farby → Lagre. Overiť cez API: `config/settings_data.json`
   živej témy má blok `shopify://apps/inbox/blocks/chat/...` s `"disabled": false`.

## Pasce
- **Automatické texty Shopify sú plné greenwashingu** (økologisk, biologisk nedbrytbar, „15 år global merittliste“,
  zdravotné tvrdenia). Idú aj do ChatGPT/Copilot — nikdy „Publiser alle“ bez čítania.
- **Kunnskapsbase číta politiky obchodu** → šablóna s [SETT INN] by sa dostala k zákazníkom. Politiky skontrolovať cez API.
- **Konektor nemá `write_legal_policies`** → politiky vkladá človek ručne.
- **Podobné názvy politík** (Vilkår for bruk vs. Retningslinjer for angrerett) → text sa vložil do zlej. Vždy dať
  slovenský preklad názvu a po uložení overiť cez API.
- Zmena témy = živý web → ústupová cesta: Témy → Prispôsobiť → App-innbygginger → Inbox vypnúť → Lagre.
- Pri prepnutí na inú tému (napr. „PO SVIATKOCH 2027“) treba chat zapnúť aj tam.
