---
about: disruptions
summary: Start here. What a disruption has (a start, an end, stations and causes), the nine groups of causes, and what to read next.
credit: "Own figures: Dutch rail mart, made from the open data of Rijden de Treinen (CC BY 4.0)."
---
# How a disruption is put together

A [[Disruption]] is a problem on the railway that passengers are told about. This page shows what we know of each one, and where to read more.

## One disruption, from start to end

On the morning of 20 November 2025 there was frost on the wires between Utrecht and Rhenen. In the data that looks like this:

```mermaid
flowchart LR
  D((Disruption))
  D -- started at --> S["20 November 2025, 6:09"]
  D -- ended at --> E["20 November 2025, 9:29"]
  D -- affects station --> P["Bunnik, Maarn<br>and 4 more stations"]
  D -- has cause --> C[Frost on the overhead wires]
  C -- is a --> G[Weather cause]
```

- **It has a [[disruption-start|start]] and an [[disruption-end|end]].** That is when the message for passengers appeared and disappeared. The time between them is the
  [[disruption-duration|duration]], here 200 minutes.
- **It has [[affected-station|affected stations]].** Half of the disruptions have four or fewer. One had 51.
- **It has a [[Cause]].** In fact two, but they are nearly always the same: see [[Which cause counts?]]

## One problem can be several disruptions

A disruption belongs to a part of the railway, and not to what went wrong. The same frost gave six of them that morning, each for its own part. So 12,640
disruptions in 2024 and 2025 doesn't mean that 12,640 things broke.

## The nine groups of causes

| Group | Disruptions | Half lasted longer than | For example |
|---|---:|---:|---|
| [[Rolling stock cause]] | 5,260 | 29 min | [[broken-down-train\|broken down train]] |
| [[Infrastructure cause]] | 2,970 | 117 min | [[signal-failure\|signal failure]] |
| [[External cause]] | 1,672 | 35 min | [[people-on-the-track\|people on the track]] |
| [[Accident cause]] | 1,023 | 126 min | [[collision]] |
| [[Unknown cause]] | 556 | 55 min | [[technical-investigation\|technical investigation]] |
| [[Staff cause]] | 469 | 428 min | [[staffing-problems\|staffing problems]] |
| [[Logistical cause]] | 322 | 134 min | [[earlier-disruption\|earlier disruption]] |
| [[Works cause]] | 291 | 157 min | [[overrunning-engineering-works\|overrunning engineering works]] |
| [[Weather cause]] | 77 | 142 min | [[slippery-rails\|slippery rails]] |

These are the groups that the source uses. They say where a cause was, and not whose fault it is.

## What isn't in it

- How many passengers it hit, and how many trains.
- Which train was late because of it. A disruption and a train meet only in a station and a time.
- Small delays. NS gives no message when only a few trains are late.

## Read on

- [[Often or long?]] compares the most common causes, and explains why you shouldn't add up durations.
- [[Which cause counts?]] is about the two causes, and when they differ.
- [[Frost, slippery rails and wind]] shows how little of the weather ends up in the figures.
- [[When is a train on time?]] is about single trains instead of disruptions.
