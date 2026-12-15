# Odosielanie z doménovej schránky cez Gmail agenta („Odoslať ako“)

*Prvýkrát 2026-12-15: salg@isokor-skandinavia.no (One.com) → Gmail isokor.agent. Všeobecný vzor (aj pre HUGSA / Monikinho agenta).*

## Prečo takto
Agent beží v cloude, ktorý má von len HTTPS — na poštový server (IMAP/SMTP) sa priamo nedostane
(test 15. 12.: imap.one.com / send.one.com sa ani nepreložia). Heslo schránky nesmie ležať v cloude.
Riešenie: schránka sa **prepošle** do Gmailu agenta a Gmail **odosiela ako** schránka cez SMTP poskytovateľa.
Heslo zadá človek raz do Gmailu, agent ho nikdy nevidí.

## Postup
1. Poskytovateľ (One.com): založiť schránku, nastaviť preposielanie na Gmail agenta → v Gmaile potvrdiť „Verify email forward“.
2. Test príjmu **z inej adresy** (nie z Gmailu agenta).
3. Gmail filter: `to:<schránka>` → Nikdy do spamu + štítok (napr. **Salg**) + použiť aj na existujúce.
4. Gmail → Nastavenia → Účty a import → Odosielať poštu ako → Pridať ďalšiu adresu:
   meno = oficiálny názov firmy (overiť v registri), alias nechať.
5. SMTP: **send.one.com**, port **587 TLS**, meno = **celá adresa**, heslo schránky → kód overenia príde cez preposielanie.
6. Pri novej adrese kliknúť **nastaviť ako predvolené** + „Vždy odpovedať z predvolenej adresy“.
7. Test: agent pošle e-mail, `get_thread` METADATA → `sender` musí byť doménová adresa.

## Pasce
- Gmail **predvyplní zlý server** (mx1…one.com = prijímací) a meno bez domény → prepísať.
- Gmail konektor **nevie zvoliť odosielateľa** → bez „predvolené“ ide pošta z @gmail.com (test 1 zlyhal presne takto).
- Správa poslaná z Gmailu agenta na vlastnú preposielanú schránku sa do Doručenej nevráti (Gmail ju skryje) → test z inej adresy.
- Nová doména: prvá preposlaná správa padla do spamu → filter „Nikdy do spamu“ hneď.
- Filter vytvorený bez štítka sa ľahko prehliadne → overiť `list_labels`.
- Nová doména = riziko spamu u príjemcov: prvé 2 týždne max 10–20 osobných e-mailov denne.
