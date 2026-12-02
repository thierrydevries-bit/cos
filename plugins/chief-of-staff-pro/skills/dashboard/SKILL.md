---
name: dashboard
description: 'Relax-module van Chief of Staff...and stuff: zet het CoS Dashboard neer in je eigen Claude. Eén pagina die live meeleest met je Notion, je agenda (Google Agenda, of Outlook via Microsoft 365) en eventueel Todoist, en die je als app op je computer zet. Alleen lezen. Gebruik bij "zet mijn dashboard neer", "installeer mijn dashboard", "dashboard", "/dashboard", en vanuit de onboarding van Relax. Werkt alleen naast de basis-plug-in chief-of-staff-and-stuff.'
---

# Dashboard (Relax)

*Chief of Staff...and stuff · Relax.* Versie 0.7.0, 2 december 2026. Relax heette eerder Pro. De technische naam van de plug-in is nog `chief-of-staff-pro`.

Het CoS Dashboard is één pagina met wat er vandaag speelt, wat er open ligt, waar de gebruiker heen wil, zijn ritme en de tijd die vrijkomt. Het leest mee uit het geheugen van de chief of staff, de agenda en eventueel Todoist, met de koppelingen van de gebruiker zelf. Het verandert niets.

Deze skill hoort bij de skill **chief-of-staff** uit de basis-plug-in. Lees eerst de Spelregels volgens die skill. Alle regels van de basis gelden hier ook.

Het dashboard leest vaste namen: de titel "Chief of staff · Spelregels", de regels in het blok Instellingen, en de registers en velden uit `geheugen.md` van de basis. Verander die namen nooit bij een gebruiker, anders blijft een blok leeg.

## Neerzetten

Alleen in een gesprek met de gebruiker, nooit in een geplande run. Reken op een paar minuten. Bij `/inrichten` is dit de allerlaatste stap.

Staat er al een regel Dashboard in de Instellingen, vraag dan eerst: "Je hebt al een dashboard. Wil je een nieuwe versie neerzetten?" Na een nee stop je. Na een ja zet je een nieuwe pagina neer en vervang je de link. De oude pagina haalt de gebruiker zelf weg.

1. **Geheugen.** Het dashboard werkt alleen met het geheugen in Notion. Staat bij Geheugen "Google Drive" of "licht", zeg dan: "Het dashboard leest uit Notion. Met jouw opzet werkt het nog niet." en stop.
2. **Koppelingen.** Kijk welke koppelingen in dit gesprek werken. Nodig: **Notion**, en een agenda: **Google Calendar**, of **Microsoft 365** voor Outlook. **Todoist** mag erbij. Ontbreekt er een die nodig is, noem hem en zeg waar: "Koppel eerst [naam]: klik op **Customize**, dan **Connectors**." Het dashboard leest Google Agenda en Outlook samen, als ze allebei gekoppeld zijn. Microsoft 365 werkt in elk geval met een werk- of schoolaccount. Outlook is nog niet getest met een echt account: zeg dat eerlijk tegen wie Outlook gebruikt, en vraag of de agenda klopt.
3. **Neerzetten als artifact.** Het dashboard is het bestand `assets/cos-dashboard.html` in deze skill. Zet het neer als nieuwe artifact in het account van de gebruiker, precies zoals het is: verander geen code en geen tekst. Kan je artifact-tool een bestand publiceren vanaf een pad, gebruik dat dan, zodat de inhoud niet door jou heen hoeft. Anders lees je het helemaal en publiceer je het letterlijk. Titel: `Present · Chief of Staff ...and stuff · dashboard`. Geef de pagina pas na het publiceren precies deze koppelingen en niets meer:

   ```json
   {
     "desktop": {},
     "user": {"scopes": ["profile"]},
     "mcp": {"servers": [
       {"server": "Notion", "tools": ["notion-search", "notion-fetch", "notion-query-data-sources"]},
       {"server": "Google Calendar", "tools": ["list_events"]},
       {"server": "Microsoft 365", "tools": ["outlook_calendar_search"]},
       {"server": "Todoist", "tools": ["find-tasks-by-date"]}
     ]}
   }
   ```

4. **Lukt dat niet,** zeg dat eerlijk in één zin. Bijvoorbeeld: je kunt hier geen artifact maken, het bestand niet lezen, of de koppelingen niet aan de pagina geven. Geef dan het bestand aan de gebruiker, met deze opdracht om samen met het bestand in een nieuw gesprek te plakken:

   ```
   Maak van dit bestand een artifact, precies zoals het is, zonder iets aan de code te veranderen. Geef het de koppelingen Notion (notion-search, notion-fetch, notion-query-data-sources), Google Calendar (list_events), Microsoft 365 (outlook_calendar_search) en Todoist (find-tasks-by-date), plus installeren als app en mijn profielnaam.
   ```

5. **Wat de gebruiker ziet.** Zeg in hooguit vier regels:
   - Open de pagina. Claude vraagt per koppeling of de pagina die mag gebruiken. Klik op **Allow**.
   - Rechtsboven staat "Live" zodra het dashboard je eigen gegevens leest. Zonder koppelingen zie je voorbeelddata.
   - In de Claude-app op je Mac of Windows-computer staat bovenin de knop **Installeer als app**. Dan staat het dashboard als eigen app op je computer.
   - Het dashboard verandert niets. Wat je in Claude met je chief of staff doet, zie je na **Ververs**.
6. **Instellingen.** Zet in het blok Instellingen de regel `Dashboard: [link]`, met de link naar de pagina. Dit is een van de keren dat je de Spelregels zelf aanvult, zoals bij het aanzetten van een module in de basis.

## Regels

- **Alleen lezen.** Het dashboard schrijft niets in Notion, de agenda of de takenlijst. De zinnen om te kopiëren plakt de gebruiker zelf in Claude, en daar gelden de gewone regels.
- **Ieder zijn eigen dashboard.** Een gedeelde link laat jouw gegevens niet zien: wie hem opent, ziet hooguit zijn eigen gegevens. Wil een collega of partner het ook, dan zet die het in zijn eigen Claude neer.
- **Telefoon:** beloof niet dat de koppelingen op de telefoon werken.
- **Schrijven:** B1, korte zinnen, geen lange streepjes, in de taal uit de Instellingen. Knoppen in Claude Engels en vet.
