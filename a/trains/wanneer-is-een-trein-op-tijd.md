---
title: Wanneer is een trein op tijd?
about:
  - delay
  - arrival-delay
  - cancellation
summary: Waarom dezelfde treinen voor 85% of voor 95% op tijd kunnen zijn, en welke drie keuzes je maakt voordat je telt.
lang: nl
translates: trains/when-is-a-train-on-time
aliases:
  - Punctualiteit
unlinked:
  - spoor
credit: "Eigen cijfers: Dutch rail mart, gemaakt van de open data van Rijden de Treinen (CC BY 4.0)."
---
# Wanneer is een trein op tijd?

Een [[delay|vertraging]] is een aantal minuten. Of een trein *op tijd* was, staat niet in de gegevens: dat bepaal je zelf
met drie keuzes. Samen maken die het verschil tussen 85% en 95% voor dezelfde treinen.

## Keuze 1: hoeveel minuten is nog op tijd?

Geen grens is goed voor elke vraag. Dit zijn alle aankomsten van treinen in 2025, zonder de vervallen aankomsten:

| Minder dan | Deel van de aankomsten |
|---|---:|
| 3 minuten te laat | 90,5% |
| 5 minuten te laat | 95,2% |
| 10 minuten te laat | 98,3% |
| 15 minuten te laat | 99,2% |

Schrijf dus nooit "95% op tijd" zonder de grens erbij.

## Keuze 2: wat doe je met treinen die uitvallen?

Bij [[cancellation|uitval]] is er geen [[arrival-delay|aankomstvertraging]], want de trein kwam nooit. In 2025 gold dat voor
5,7% van de geplande aankomsten. Met een grens van 5 minuten krijg je:

| Vervallen aankomsten | Op tijd in 2025 |
|---|---:|
| weggelaten | 95,2% |
| geteld als te laat | 89,7% |
| per ongeluk geteld als 0 minuten vertraging | 95,5% |

> [!warning] Die fout is snel gemaakt
> De bron schrijft een vertraging van 0 bij een vervallen stop. Neem je zomaar een gemiddelde, dan maakt elke trein die
> nooit kwam het spoor mooier dan het is.

Gewoonlijk laat je ze weg, en noem je het deel dat uitviel ernaast:

$$
\text{op tijd} = \frac{\text{aankomsten onder de grens}}{\text{aankomsten die er waren}}
$$

## Keuze 3: tel je treinen of reizigers?

Hierboven tellen we *aankomsten*: een volle intercity in de spits telt even zwaar als een bijna lege trein in de nacht.
NS telt *reizen* van reizigers: het deel dat met minder dan zoveel minuten vertraging op de bestemming
aankomt[^ns2024]. Dat kan veel slechter uitvallen. Door een trein die 4 minuten te laat is, mis je misschien je overstap,
en dan ben je een half uur te laat.

## De officiële cijfers kregen een andere grens

| Jaar | Grens | Reizen op tijd |
|---|---|---:|
| 2024[^ns2024] | 5 minuten | 89,4% |
| | 15 minuten | 97,1% |
| 2025[^ns2025] | 3 minuten | 85,5% |
| | 10 minuten | 95,3% |

Van 89,4% naar 85,5% lijkt een slecht jaar. Dat is het niet: de grens werd strenger. Met dezelfde grens ging onze eigen
telling van aankomsten omhoog, van 94,3% in 2024 naar 95,2% in 2025.

> [!note]
> De officiële cijfers gaan over reizigers op het hoofdrailnet, waar NS rijdt. De onze gaan over de aankomsten van alle
> treinen van alle vervoerders. Zet die twee niet in één grafiek.

## Wat je bij een cijfer schrijft

1. De grens, in minuten.
2. Wat je deed met treinen die uitvielen.
3. Treinen of reizigers, en van welke vervoerders.
4. De periode.

Nog een beperking van deze gegevens: een vertraging van 0 kan ook een trein zijn die te vroeg was. De bron maakt daar geen
verschil tussen.

In het Engels: [[When is a train on time?]]

[^ns2024]: NS, [Jaarverantwoording 2024](https://zoek.officielebekendmakingen.nl/blg-1195009.pdf).
[^ns2025]: NS, [Jaarverantwoording 2025](https://zoek.officielebekendmakingen.nl/blg-1249855.pdf).
