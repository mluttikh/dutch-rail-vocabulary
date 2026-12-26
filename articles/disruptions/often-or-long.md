---
about:
  - disruption-duration
  - broken-down-train
  - signal-failure
summary: Broken down trains cause the most disruptions, but half of the signal failures last longer than two hours.
credit: "Own figures: Dutch rail mart, made from the open data of Rijden de Treinen (CC BY 4.0)."
---
# Often or long?

What disrupts the trains most? That depends on whether you ask how *often* or how *long*.

![Broken down trains cause the most disruptions, 4,486 of them, and half last longer than 27 minutes. Signal failures, collisions and points failures are rarer, 665 to 963, but half last longer than about two hours.](assets/often-or-long-1.svg)

Of the 12,640 disruptions in 2024 and 2025, more than a third had a [[broken-down-train|broken down train]] as their
[[statistical-cause|cause]]. Half of those were over within 27 minutes. A [[signal-failure|signal failure]] is much rarer,
but half of them lasted longer than two hours.

| Cause | How often | The shortest quarter, up to | Half, up to | The longest quarter, from |
|---|---:|---:|---:|---:|
| [[broken-down-train]] | 4,486 | 13 min | 27 min | 52 min |
| [[signal-failure]] | 963 | 60 min | 120 min | 195 min |
| [[collision\|Collision]] | 919 | 41 min | 140 min | 204 min |
| [[points-failure]] | 665 | 56 min | 112 min | 164 min |

## Why we don't give an average

The mean of a broken down train is 43 minutes, and not 27. A few disruptions last for days or weeks, and they pull the
mean up. The median, the middle one when you put them in order, stays where most disruptions are.

> [!tip] And don't add them up
> Disruptions overlap. Three signal failures of two hours, at the same time, are not six hours without trains.

## What the duration measures

The [[disruption-duration|duration]] runs for as long as NS showed the message about the disruption[^how]. Trains can still
be late after that. It also says nothing about how many passengers were hit: a [[disruption]] on a quiet line at night
counts as much as one at Utrecht in the rush hour.

## Ask it yourself

The figures come from the table [Disruption](https://mluttikh.github.io/dutch-rail-mart/tables/disruption.html), for 2024 and
2025. Between the two years they hardly moved: a broken down train went from 26 to 28 minutes, and a signal failure
from 120 to 121.5.

[^how]: Rijden de Treinen, [how it counts](https://www.rijdendetreinen.nl/en/statistics/explanation).
