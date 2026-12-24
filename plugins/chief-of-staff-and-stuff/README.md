# Chief of Staff...and stuff

Een chief of staff en personal assistant in je eigen Claude, zakelijk en privé. Nederlandstalig.

**Proactief:** elke werkdag een korte briefing met hooguit drie belangrijke punten en twee kleine dingen voor tussendoor, de concepten al klaar. Op vrijdag een weekreview.
**Reactief:** je vraagt iets en hij doet het werk: uitzoeken, schrijven, samenvatten, klaarzetten.
**Werkwijze:** volgens de principes van *Getting Things Done* (David Allen). Alles wat aandacht vraagt komt op één plek, wordt een volgende stap, en elke week klopt het systeem weer. Jij beslist en verstuurt, hij doet het onderhoud.

## Plug-in, skills en connectoren

- **De plug-in** is het pakket. Je voegt hem één keer toe, en alles zit erin.
- **De skills** zijn wat hij kan: de briefing, de weekreview, schrijven in jouw stem, een gesprek verwerken.
- **De connectoren** zijn waar hij bij mag: je mail, je agenda, je bestanden en je notities. Jij kiest welke je aanzet.

Hij leert van je reacties, en je kunt hem uitbreiden met modules en met je eigen connectoren.

## Wat erin zit

| Onderdeel | Wat het doet |
|---|---|
| Skill `chief-of-staff` | briefing, weekreview, toezeggingen, projecten, parkeerplaats, nee-voorstellen, de kennismaking met de pagina Over mij, het jaarplan, routine Opruimen, Inboxronde, klussen voorbereiden, modules Feestdagen, Huis en klussen en Fit & mindful |
| Skill `mijn-stem` | leert hoe jij schrijft, zodat elk concept klinkt als jij |
| Skill `van-gesprek-naar-acties` | maakt van een opname of transcript besluiten, acties en toezeggingen |
| Skill `overleg-voorbereiden` | voorbereiding van één pagina voor een afspraak, met wat er nog openstaat |
| Commando's | `inrichten`, `briefing`, `weekreview`, `noteer`, `hoofd-leegmaken`, `plan-project`, `doelen`, `jaarplan`, `challenge-accepted`, `inboxronde`, `waar-staan-we`, `kennismaking`, `ken-je-mij`, `huis`, `werk-bij` (en `mijn-stem` als skill) |
| Connectoren | Gmail en Google Calendar, Microsoft 365, Google Drive en Dropbox, Notion (zet aan wat je gebruikt) |

## Installeren

In claude.ai of de Claude-app: klik op **Customize**, dan **Plugins**, **Add** en **Add marketplace**. Vul bij **URL** `thierrydevries-bit/cos` in, laat **Sync automatically** aan staan en klik op **Sync**. Open daarna **Discover**, kies deze plug-in en klik op **Add**, en daarna op **Continue**. In Claude Code:

```
claude plugin marketplace add thierrydevries-bit/cos
claude plugin install chief-of-staff-and-stuff@thierrydevries
```

**Bijwerken:** met **Sync automatically** aan komt een nieuwe versie vanzelf binnen. Gebeurt dat niet, verwijder dan de marketplace, sluit Claude af en voeg hem opnieuw toe. Je geheugen in Notion of Google Drive blijft gewoon staan.

**Kosten:** de plug-in is de basis van Relax en Mindful, met lessen of persoonlijke begeleiding, zie [getpresent.nl](https://getpresent.nl/). Voor de dagelijkse briefing, de weekreview en de Inboxronde (geplande taken) heb je een betaald Claude-plan nodig, zoals Pro.

**Connectoren:** mail en agenda via Google (Gmail en Google Calendar) of Microsoft 365. Bij Microsoft 365 met een zakelijk account geeft de beheerder van dat account eenmalig akkoord. Een persoonlijk account, zoals een @outlook.com- of @hotmail.com-adres, is nog niet getest met deze plug-in. Bestanden via Google Drive of Dropbox. Kies je Google Drive als geheugen, klik dan op **Customize**, dan **Connectors**, en zet ook **Google Docs** en **Google Sheets** aan. Andere tools, zoals Trello, Pipedrive of Canva, kun je daar zelf toevoegen.

**Rechten:** zet bij elke connector de tools die schrijven of verwijderen op **Needs approval**. Dan vraagt hij eerst, en jij houdt de grip. Dat doe je onder **Customize**, dan **Connectors**, per connector.

## Gebruiken

1. Voeg de plug-in toe en klik op het tabblad **Connectors** van de plug-in op **Connect** bij je mail, agenda en Notion (of Google Drive). Ze verschijnen daarna ook onder **Customize**, dan **Connectors**. Vergeten? Dan helpt `/inrichten` je er als eerste mee, in de chat.
2. Typ `/` in een nieuwe chat en kies **inrichten**, of zeg "richt mijn chief of staff in". Open de [startpagina](https://getpresent.nl/starten/) ernaast: daar staat de checklist voor de stappen buiten de chat. Reken op een uur.
3. De drie geplande taken (de ochtendbriefing, de weekreview en de Inboxronde) plant hij na je ja zelf in. Kan dat niet in jouw Claude, dan geeft hij ze je om zelf te plannen. Bij de weekreview hoort een terugkerend blok van een half uur in je agenda: de taak maakt hem klaar, in het blok lees en beslis je. Neem er in het begin echt een half uur voor. Later is een kwartier vaak genoeg.
4. Hij vraagt wat je al jaren wilt doen, maar waar het nooit van komt. Dat maak je samen klein, en de weekreview houdt het je elke week voor. Eens per maand vraagt hij hoe het staat. Gelukt? Dan vink je het af.
5. Reageer de eerste twee weken op elke briefing. Daar leert hij van.
6. In je eerste drie weekreviews vraagt hij of je verder wilt met de kennismaking. Zeg in een nieuw gesprek "ken je mij" om te zien wat hij van je weet. Daarna vraagt hij één keer of je een test of profiel hebt gedaan dat iets van jou laat zien. Delen mag, alleen wat je wilt.
7. Wil je ook eens naar je jaar kijken? Typ `/jaarplan`, op elk moment in het jaar. Je kiest een kwartier, een uur of een dagdeel. Je kijkt terug op wat energie gaf en wat energie kostte, en kiest hooguit drie doelen voor dit kwartaal. De weekreview houdt je plan levend met één regel per week. Nu geen zin? Noem een maand, dan vraagt hij het dan.

Losse dingen tussendoor: "noteer: bel de gemeente", "bespreek met Sanne: de planning", "wat kan ik nu doen?", "plan dit project", "hoofd leegmaken", "andere toon", "bereid deze klus voor: de plint ophangen", "zet weg: kerstverlichting, zolder", "zet de ticketradar aan".

## Relax

Meer begeleiding nodig? Er is ook **Chief of Staff...and stuff · Relax**, uit dezelfde marketplace. Relax vult aan en overschrijft niets: zonder Relax werkt deze plug-in precies hetzelfde. Heb je een startpakket van je inrichtsessie, dan leest `/inrichten` dat in en vraagt alleen naar wat ontbreekt. Dat werkt ook zonder Relax. Relax heette eerder Pro. De installatienaam is nog `chief-of-staff-pro`.

## Gegevens

De plug-in zelf bewaart en verstuurt niets. Claude leest je mail, agenda, bestanden en notities via de connectoren die jij aanzet, en schrijft alleen in je eigen geheugen (Notion of Google Drive) en als concept in je mail. Versturen, accepteren, bestellen, betalen en verwijderen doet hij nooit. Met de Inboxronde zet hij na jouw akkoord labels op je mail. Op jouw verzoek meldt hij je af in de browser. Daarvoor opent hij alleen de laatste mail van die afzender. Bij Opruimen verplaatst hij alleen na jouw ja, naar "Op te ruimen", naar Archief of naar mappen die jullie afspraken. Blokken zet hij alleen na jouw ja in je eigen agenda. Bij het inrichten leest hij, na je akkoord, tot 30 mails die je de laatste 90 dagen zelf verstuurde. Daarvan bewaart hij alleen hoe je schrijft, geen inhoud. Wat je in de kennismaking vertelt, staat in je eigen geheugen: op de pagina Over mij en als regels in je Spelregels. Maak je een jaarplan, dan zie je de tekst eerst en bewaart hij die pas na je ja, op een eigen pagina. De briefing gebruikt daarvan alleen de doelen die je zelf in je Focus zet. "Haal het weg" maakt de pagina leeg. De zin bij Gelukt als staat ook op de pagina van de stand. Die is privé tot jij hem deelt. Werk je zonder geheugen, dan staat het in de opdracht van je geplande taken. De geplande taken maakt hij alleen aan na jouw ja. De module Huis en klussen bewaart van een paspoort of ID-kaart alleen de maand waarin hij verloopt, nooit een nummer, een foto of waar hij ligt. De module Fit & mindful kijkt alleen naar je agenda en vraagt of bewaart geen gezondheidsgegevens. Wat je onder *Niet openen* of *Alleen kop* zet, blijft dicht.

De Inboxronde is getest met Gmail, niet met Microsoft 365. Daar krijg je alleen de voorstellen en de stappen. Afmelden in de browser werkt alleen als de Claude-app open staat op je computer, of met Claude in Chrome.

## Licentie

[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): gebruiken en aanpassen in je eigen werk mag, ook als ondernemer, met naamsvermelding. Doorverkopen of als betaalde dienst aanbieden niet. Gemaakt door [Thierry de Vries](https://thierrydevries.nl). Hulp bij inrichten: [getpresent.nl/inrichten](https://getpresent.nl/inrichten/).

Het jaarplan is geïnspireerd op het jaarplan van Ernst-Jan Pfauth, uit zijn boek *Intentioneel leven*. Meer weten? [intentioneelleven.nl](https://intentioneelleven.nl). Hij is niet verbonden aan deze plug-in. De bron en de licentie staan in [BRONNEN.md](BRONNEN.md).

GTD® en Getting Things Done® zijn merken van de David Allen Company. Deze plug-in is daar niet aan verbonden.
