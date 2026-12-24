# Chief of Staff...and stuff

Een Nederlandstalige chief of staff en personal assistant voor Claude, als plug-in. Elke werkdag een korte briefing, toezeggingen bewaken, concepten klaarzetten en op vrijdag een weekreview, volgens de principes van *Getting Things Done*: alles wat aandacht vraagt komt op één plek, en elk ding krijgt een volgende stap, zodat niets wegvalt.

**Kosten:** de plug-in is de basis van Relax en Mindful, met lessen of persoonlijke begeleiding, zie [getpresent.nl](https://getpresent.nl/). Voor de dagelijkse briefing, de weekreview en de Inboxronde (geplande taken) heb je een betaald Claude-plan nodig, zoals Pro.

**Plug-in, skills en connectoren:** de plug-in is het pakket, de skills zijn wat hij kan, de connectoren zijn waar hij bij mag. Hij leert van je reacties en je kunt hem uitbreiden.

**Connectoren:** mail en agenda via Google (Gmail en Google Calendar) of Microsoft 365. Bij Microsoft 365 met een zakelijk account geeft de beheerder van dat account eenmalig akkoord. Een persoonlijk account, zoals een @outlook.com- of @hotmail.com-adres, is nog niet getest met deze plug-in. Bestanden via Google Drive of Dropbox, geheugen in Notion. Kies je Google Drive als geheugen, klik dan op **Customize**, dan **Connectors**, en zet ook **Google Docs** en **Google Sheets** aan.

## Installeren

In claude.ai of de Claude-app: klik op **Customize**, dan **Plugins**, **Add** en **Add marketplace**. Vul bij **URL** in:

```
thierrydevries-bit/cos
```

Laat **Sync automatically** aan staan en klik op **Sync**. Open daarna **Discover**, kies **Chief of Staff...and stuff** en klik op **Add**. Claude waarschuwt dat een plug-in code kan draaien: klik op **Continue**.

**Bijwerken:** met **Sync automatically** aan komt een nieuwe versie vanzelf binnen. Gebeurt dat niet, verwijder dan de marketplace, sluit Claude af en voeg hem opnieuw toe. Je geheugen in Notion of Google Drive blijft gewoon staan.

In Claude Code:

```
claude plugin marketplace add thierrydevries-bit/cos
claude plugin install chief-of-staff-and-stuff@thierrydevries
```

Daarna: typ `/` in een nieuwe chat en kies **inrichten**. Houd de [startpagina met de checklist](https://getpresent.nl/starten/) ernaast open. De [triage-checklist (pdf)](docs/triage-checklist.pdf) helpt je de vragen vooraf te beantwoorden.

## Relax

In dezelfde marketplace staat ook **Chief of Staff...and stuff · Relax**, voor wie meer begeleiding wil in de eerste week. Dat kan als je zelf inricht, en ook als je samen met Thierry inricht. Relax vult de basis aan en overschrijft niets. Eerste module: de onboarding, één stap per werkdag in de eerste week. Zie [de README van Relax](plugins/chief-of-staff-pro/README.md). Relax heette eerder Pro. De installatienaam is nog `chief-of-staff-pro`.

Meer uitleg: [plugins/chief-of-staff-and-stuff/README.md](plugins/chief-of-staff-and-stuff/README.md). Wijzigingen: [CHANGELOG.md](CHANGELOG.md).

## Licentie

[CC BY-NC 4.0](LICENSE): gebruiken in je eigen werk mag, ook als ondernemer. Doorverkopen of als betaalde dienst aanbieden niet. Gemaakt door [Thierry de Vries](https://thierrydevries.nl).

Het jaarplan (`/jaarplan`) is geïnspireerd op het jaarplan van Ernst-Jan Pfauth, uit zijn boek *Intentioneel leven*. Meer weten? [intentioneelleven.nl](https://intentioneelleven.nl). Bron en licentie: [BRONNEN.md](plugins/chief-of-staff-and-stuff/BRONNEN.md).
