# Chief of Staff...and stuff · Relax

Een uitbreiding op [Chief of Staff...and stuff](../chief-of-staff-and-stuff/README.md), met meer begeleiding. Relax vult de basis aan en overschrijft niets. Zonder de basis werkt Relax niet. Relax heette eerder Pro. De installatienaam is nog `chief-of-staff-pro`.

## Wat erin zit

| Onderdeel | Wat het doet |
|---|---|
| Skill `onboarding` | De eerste week na het inrichten. Elke werkdag één stap, met een blok van 30 tot 45 minuten in je agenda: een kwartier voor de les, de resterende tijd om te testen en te finetunen. De lessen zelf volgen nog. De stap staat elke ochtend onderaan je briefing. |
| Skill `tempo` | Bewaakt je ritme vanuit de agenda: hooguit één regel per dag en één regel in de weekreview. Zeg "zet tempo aan". |
| Skill `inbox-dashboard` | Een maandelijks dashboard bij de Inboxronde: kerncijfers, wat wacht en het effect over de maanden. Zeg "zet het inboxdashboard aan". |
| Skill `dashboard` en `/dashboard` | Zet het CoS Dashboard neer in je eigen Claude: één pagina met je dag, wat er open ligt, je koers, je ritme en de tijd die vrijkomt. Het leest live mee met je Notion, je agenda (Google Agenda en Outlook via Microsoft 365, samen als je ze allebei hebt) en eventueel Todoist, en je zet het als app op je computer. Alleen lezen. Zeg `/dashboard`. |
| Skill `huis-seizoen` | Seintjes voor het huis, met de module Huis en klussen uit de basis: een vorstcheck voor de buitenkraan, onderhoud dat eraan komt, een paspoort dat verloopt, spullen voor het nieuwe seizoen en de grote schoonmaak in april en oktober. Hooguit één regel in de briefing en twee in de weekreview. |

De vijf stappen: het inrichten zelf (alleen of samen), je briefing en één mail, tegen je telefoon praten, je hoofd leegmaken, en je weekreview.

## Installeren

Eerst de basis, dan Relax, uit dezelfde marketplace. In claude.ai of de Claude-app: klik op **Customize**, dan **Plugins**. Staat de marketplace `thierrydevries-bit/cos` er al, open dan **Discover**, kies **Chief of Staff...and stuff · Relax** en klik op **Add**. In Claude Code:

```
claude plugin install chief-of-staff-pro@thierrydevries
```

In Claude Code komt de basis dan vanzelf mee.

## Gebruiken

Na het inrichten, alleen of in een sessie: zeg "start de onboarding". Aan het eind van `/inrichten` biedt de chief of staff het ook zelf aan. De chief of staff stelt vier blokken voor in je agenda en zet ze erin na je go. Als allerlaatste stap van het inrichten zet hij je dashboard neer. Lukt dat niet meer die dag, dan komt het op dag 2. Daarna staat elke ochtend de stap van vandaag onderaan je briefing.

## Gegevens

Relax bewaart en verstuurt zelf niets. Het schrijft alleen vijf regels in je Spelregels (Onboarding, Prikbord, Tempo, Inboxdashboard en Dashboard), zet bij Huis en klussen een merkteken "gemeld" in Notitie, zet op je verzoek andere maanden voor de grote schoonmaak bij Huis, vult na je woord Laatst gedaan in, en zet na je go eigen blokken zonder gasten in je agenda. Het dashboard is een pagina in je eigen Claude. Het leest met jouw koppelingen en alleen voor jou; het schrijft nergens in. Een gedeelde link laat jouw gegevens niet zien. Verder gelden de afspraken van de basis.

## Licentie

[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl), net als de basis. Gemaakt door [Thierry de Vries](https://thierrydevries.nl).
