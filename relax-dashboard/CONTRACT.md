# Contract: wat het CoS Dashboard leest

Het dashboard (Relax) leest vaste namen uit het geheugen van de chief of staff. Verandert een van deze namen in de plug-in, dan blijft een blok in het dashboard leeg. `tools/releasecheck.py` controleert dat deze namen in `geheugen.md` van de basis en in het gebouwde dashboard blijven staan.

## Spelregels

- De pagina heet **"Chief of staff · Spelregels"**. Het dashboard zoekt op die titel.
- Regels in het blok Instellingen, in de vorm `Sleutel: waarde`. Vet mag. Een waarde die met `[` begint, telt als leeg.

| Sleutel | Wat het dashboard ermee doet |
|---|---|
| `Naam` | de groet, alleen de voornaam |
| `Gelukt als` | de zin bij Koers |
| `Taken` | welke takenapp, bij Tools |
| `Weekreview` | dag en tijd, bijvoorbeeld "vrijdag 15:00" |
| `Challenge` | "wat, van JJJJ-MM-DD tot JJJJ-MM-DD". Meer dan één mag als "(1) wat, (2) wat, van ... tot ...". De plug-in houdt het op één tegelijk |
| `Volgende challenge` | optioneel: "wat, van JJJJ-MM-DD". De plug-in schrijft dit (nog) niet; leeg toont niets |
| `Onboarding` | startdatum, voor de teller van dag 1 tot 21 |
| `Kennismaking` | startdatum als Onboarding ontbreekt, en "N van 4" |
| `Inboxronde` | "maandelijks" zet het vinkje bij Je inrichting |
| `Dashboard` | de link naar het dashboard zelf; de skill dashboard zet hem |

## Registers in Notion

Gezocht op exacte titel, bij voorkeur onder de pagina "Chief of staff".

| Register | Velden en waarden |
|---|---|
| `Toezeggingen` | Wat, Wie, Status (Open, Inbox, Wacht op ander), Richting ("Mij beloofd", en de andere richtingen), Deadline, Omvang (XS, S, M, L, XL; ook Klein, Middel, Groot), Laatst gecontroleerd, Domein |
| `Projecten` | Project, Status (Actief, Wacht), Volgende actie |
| `Briefinglog` | Soort (Ochtend, Weekreview), Punten (terugval: Top 3), Reactie ("Gebruikt zonder aanpassing", "Aangepast"), Datum |
| `Parkeerplaats` | Wat, Opnieuw bekijken |

## Omvang

XS is 15 minuten, S 30 minuten, M 1 uur, L 2 uur, XL een halve dag of meer. Oude waarden: Klein wordt XS, Middel en leeg worden M, Groot wordt XL.

## Punten

Elk punt op een eigen regel, het belangrijkste eerst. In een weekreview beginnen besluiten met "Besluit:" en inzichten met "Inzicht:". Het dashboard toont de bovenste drie als dagstart, de rest onder Verder, en besluiten en inzichten bij Ritme.

## Koppelingen van de pagina

desktop, user (profile), en mcp: Notion (notion-search, notion-fetch, notion-query-data-sources), Google Calendar (list_events), Microsoft 365 (outlook_calendar_search), Todoist (find-tasks-by-date). Dezelfde lijst staat in `plugins/chief-of-staff-pro/skills/dashboard/SKILL.md`. Notion gaat altijd mee; Google Calendar, Microsoft 365 en Todoist alleen als de gebruiker ze bij het neerzetten kiest. Een koppeling die niet meegaat, geeft de pagina een lege plek met uitleg, geen fout.

## Bron en bouwen

- De bron is `src.html` met de iconen in deze map. Pas nooit het gebouwde bestand aan.
- Bouwen: `python3 relax-dashboard/build.py`. Controleren: `python3 relax-dashboard/build.py --check`.
- Het gebouwde bestand staat in `plugins/chief-of-staff-pro/skills/dashboard/assets/cos-dashboard.html`.
