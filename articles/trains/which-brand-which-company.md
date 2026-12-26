---
title: Which brand, which company?
about:
  - train-operator
  - blauwnet
  - rrreis
  - runsUnderBrand
summary: Blauwnet and RRReis are names on trains, not companies. Who runs them, and what changed on 14 December 2025.
credit: "Own figures: Dutch rail mart, made from the open data of Rijden de Treinen (CC BY 4.0)."
---
# Which brand, which company?

Ask who runs a train in the Netherlands, and you may get the name of a brand. *Blauwnet* and *RRReis* are on the trains,
but no company has that name. "Blauwnet is not an operator, but a cooperation between regional
operators", says its own website[^blauwnet].

That is why a [[train-operator|train operator]] in this vocabulary is one of two things: a [[Company|company]] or a
[[Brand|brand]].

## Who runs under which name

```mermaid
flowchart LR
  K[Keolis] --> B([Blauwnet])
  A[Arriva] --> B
  K --> R([RRReis])
  A -->|since 14 Dec 2025| R
```

| Brand | Company | Trains between |
|---|---|---|
| Blauwnet | Keolis | Zwolle and Kampen, Zwolle and Enschede |
| Blauwnet | Arriva | Zwolle and Emmen, Almelo and Hardenberg, Zutphen and Oldenzaal |
| RRReis | Keolis | Amersfoort and Ede-Wageningen |
| RRReis | Arriva | the Achterhoek and Rivierenland, from Arnhem, Zutphen and Apeldoorn[^achterhoek] |

Blauwnet's website also lists two lines into Germany, which Eurobahn and DB run. In the data those trains are at
[[eurobahn|Eurobahn]] and [[db|DB]], and not at Blauwnet.

## What changed on 14 December 2025

The new timetable started that day, and the source began to write other names. For a few days it even wrote numbers. These
are train services in the working week before and the one after:

| Name in the source | 8 to 12 December | 15 to 19 December |
|---|---:|---:|
| Arriva | 5,943 | 4,908 |
| 69, later *RRReis A* | 0 | 1,487 |
| Blauwnet | 2,072 | 0 |
| 154, later *Blauwnet A* | 0 | 1,158 |
| 155, later *Blauwnet K* | 0 | 922 |

Count by the name in the source, and Arriva seems to lose a sixth of its trains in a week, while Blauwnet disappears. Neither
happened.

> [!tip] Compare months by group
> Here, [[arriva|Arriva]] keeps its trains under the brand RRReis, [[rrreis|RRReis]] has only those of Keolis, and
> [[blauwnet|Blauwnet]] stays one group. The tables have that in the column `operator_group` of
> [Operator](https://mluttikh.github.io/dutch-rail-mart/tables/operator.html). The name as written is in
> `operator_name`.

## What you can't ask

*Which companies run under the brand Blauwnet?* has a good answer: [[keolis|Keolis]] and Arriva. *Which company ran this
Blauwnet train?* has none before 14 December 2025, because the source only wrote the brand. The relation
[[runsUnderBrand|runs under brand]] says who *can* run a train, and not who did.

More will change. Blauwnet says that its trains will run as RRReis when they are due for renewal[^blauwnet]. We found no
firm date.

[^blauwnet]: [blauwnet.nl](https://www.blauwnet.nl/), read on 26 December 2026. The quote is our translation.
[^achterhoek]: Treinreiziger.nl, [Achterhoek-Rivierenland](https://www.treinreiziger.nl/achterhoek-rivierenland-meer-verbindingen-en-toilet-in-trein/), 16 October 2024, in Dutch. The change of name also shows in the data.
