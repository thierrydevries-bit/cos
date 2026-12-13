---
name: dashboard
description: 'Relax-module van Chief of Staff...and stuff: zet het CoS Dashboard neer in je eigen Claude. Eén pagina die live meeleest met je Notion, je agenda (Google Agenda, of Outlook via Microsoft 365) en eventueel Todoist, en die je als app op je computer zet. Alleen lezen. Gebruik bij "zet mijn dashboard neer", "installeer mijn dashboard", "dashboard", "/dashboard", en vanuit de onboarding van Relax. Werkt alleen naast de basis-plug-in chief-of-staff-and-stuff.'
---

# Dashboard (Relax)

*Chief of Staff...and stuff · Relax.* Versie 0.8.0, 13 december 2026. Relax heette eerder Pro. De technische naam van de plug-in is nog `chief-of-staff-pro`.

Het CoS Dashboard is één pagina met wat er vandaag speelt, wat er open ligt, waar de gebruiker heen wil, zijn ritme en de tijd die vrijkomt. Het leest mee uit het geheugen van de chief of staff, de agenda en eventueel Todoist, met de koppelingen van de gebruiker zelf. Het verandert niets.

Deze skill hoort bij de skill **chief-of-staff** uit de basis-plug-in. Lees eerst de Spelregels volgens die skill. Alle regels van de basis gelden hier ook.

Het dashboard leest vaste namen: de titel "Chief of staff · Spelregels", de regels in het blok Instellingen, en de registers en velden uit `geheugen.md` van de basis. Verander die namen nooit bij een gebruiker, anders blijft een blok leeg.

## Neerzetten

Alleen in een gesprek met de gebruiker, nooit in een geplande run. Reken op een paar minuten.

**Wanneer.** Het dashboard is een extraatje voor wie klaar is met de onboarding. Je biedt het niet aan tijdens `/inrichten` en niet tijdens de onboarding. De onboarding noemt het één keer, na stap 5. Vraagt de gebruiker er zelf om, dan zet je het altijd neer. Het dashboard is nieuw: zeg dat eerlijk, en dring nooit aan.

Staat er al een regel Dashboard in de Instellingen, vraag dan eerst: "Je hebt al een dashboard. Wil je een nieuwe versie neerzetten?" Na een nee stop je. Na een ja zet je een nieuwe pagina neer en vervang je de link. De oude pagina haalt de gebruiker zelf weg.

1. **Geheugen.** Het dashboard werkt alleen met het geheugen in Notion. Staat bij Geheugen "Google Drive" of "licht", zeg dan: "Het dashboard leest uit Notion. Met jouw opzet werkt het nog niet." en stop.
2. **Wat wil je koppelen?** Notion is altijd nodig: daar staat het geheugen. De rest is een keuze. Vraag het als klikvraag, één vraag:

   "Wat wil je op je dashboard zien? Notion zit er altijd in. Kies wat erbij mag: a) je agenda in Google Agenda b) je agenda in Outlook c) je taken in Todoist d) niets erbij, alleen Notion."

   Meer letters mag. Stel geen koppeling voor die de gebruiker niet kiest, en vraag niet door. Kijk daarna alleen of de gekozen koppelingen in dit gesprek werken. Ontbreekt er een, noem hem en zeg waar: "Koppel eerst [naam]: klik op **Customize**, dan **Connectors**." Of laat hem weg als de gebruiker dat liever wil. Outlook gaat via **Microsoft 365** en werkt in elk geval met een werk- of schoolaccount. Het is nog niet getest met een echt account: zeg dat eerlijk tegen wie Outlook kiest, en vraag of de agenda klopt. Later iets erbij koppelen kan: dan zet je met deze skill een nieuwe versie neer.
3. **Neerzetten als artifact.** Het dashboard is het bestand `assets/cos-dashboard.html` in deze skill. Zet het neer als nieuwe artifact in het account van de gebruiker, precies zoals het is: verander geen code en geen tekst. Kan je artifact-tool een bestand publiceren vanaf een pad, gebruik dat dan, zodat de inhoud niet door jou heen hoeft. Anders lees je het helemaal en publiceer je het letterlijk. Titel: `Present · Chief of Staff ...and stuff · dashboard`. Geef de pagina pas na het publiceren de koppelingen uit stap 2, en niets meer. Hieronder staan ze allemaal. Neem `desktop`, `user` en **Notion** altijd mee. Neem **Google Calendar**, **Microsoft 365** en **Todoist** alleen mee als de gebruiker ze koos. Een koppeling die niet in de lijst staat, vraagt Claude ook niet.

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
   Maak van dit bestand een artifact, precies zoals het is, zonder iets aan de code te veranderen. Geef het de koppeling Notion (notion-search, notion-fetch, notion-query-data-sources), plus installeren als app en mijn profielnaam.
   ```

   Zet in de opdracht alleen de koppelingen die de gebruiker koos, achter Notion: Google Calendar (list_events), Microsoft 365 (outlook_calendar_search) of Todoist (find-tasks-by-date).

5. **Wat de gebruiker ziet.** Zeg in hooguit vier regels:
   - Open de pagina. Claude vraagt per koppeling of de pagina die mag gebruiken. Klik op **Allow**.
   - Rechtsboven staat "Live" zodra het dashboard je eigen gegevens leest. Lukt dat niet, dan zegt een gele balk bovenaan dat je voorbeeldgegevens ziet, en wat je kunt doen.
   - In de Claude-app op je Mac of Windows-computer staat bovenin de knop **Installeer als app**. Dan staat het dashboard als eigen app op je computer.
   - Het dashboard verandert niets. Wat je in Claude met je chief of staff doet, zie je na **Ververs**.
6. **Instellingen.** Zet in het blok Instellingen de regel `Dashboard: [link]`, met de link naar de pagina. Dit is een van de keren dat je de Spelregels zelf aanvult, zoals bij het aanzetten van een module in de basis.

## Regels

- **Alleen lezen.** Het dashboard schrijft niets in Notion, de agenda of de takenlijst. De zinnen om te kopiëren plakt de gebruiker zelf in Claude, en daar gelden de gewone regels.
- **Ieder zijn eigen dashboard.** Een gedeelde link laat jouw gegevens niet zien: wie hem opent, ziet hooguit zijn eigen gegevens. Wil een collega of partner het ook, dan zet die het in zijn eigen Claude neer.
- **Telefoon:** beloof niet dat de koppelingen op de telefoon werken.
- **Schrijven:** B1, korte zinnen, geen lange streepjes, in de taal uit de Instellingen. Knoppen in Claude Engels en vet.
