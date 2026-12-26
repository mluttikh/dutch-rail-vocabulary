---
about:
  - service-date
  - train-service
  - train-number
  - stop
summary: One real train, stop by stop, from 31 October into 1 November. Which day it belongs to, and why it has two numbers.
credit: "Own figures: Dutch rail mart, made from the open data of Rijden de Treinen (CC BY 4.0)."
---
# A train that runs past midnight

On Friday 31 October 2025 an Intercity left Rotterdam Centraal for Amersfoort. Its timetable said 23:50. It arrived on Saturday. Is it a
train of October or of November?

## Stop by stop

| [[Stop]] | Arrives | Leaves | Minutes late | [[Train number]] | On the calendar |
|---|---:|---:|---:|---:|---|
| Rotterdam Centraal | | 23:50 | 8 | 2889 | Friday 31 October |
| Rotterdam Alexander | 23:58 | 23:58 | 8 | 2889 | Friday 31 October |
| Gouda | 0:08 | 0:09 | 7 | 2889 | Saturday 1 November |
| Utrecht Centraal | 0:27 | 0:37 | 0 | 1791 | Saturday 1 November |
| Amersfoort Centraal | 0:50 | | 0 | 1791 | Saturday 1 November |

The times are those of the timetable. The minutes late are at departure, and for the last stop at arrival.

1. **It has one [[service-date|service date]]: 31 October.** That is the day in the timetable it belongs to, at every stop. So it is a train of
   October, also in Amersfoort at ten to one.
2. **Being late changes nothing.** At Rotterdam Alexander it should have left at 23:58. It left at 0:06, when it was already
   November. Its service date stayed the same.
3. **It has two train numbers.** 2889 became 1791 at Utrecht. It is still one [[train-service|train service]]: the same run goes on to
   Amersfoort.

## How many trains do this?

In 2024 and 2025 there were 4.3 million train services, without the buses. Of those, 262,000 had a stop after midnight, or 6 in 100. Some of them, 100,000,
even *started* after midnight, nearly all before two o'clock. They belong to the day before too: for the timetable, the day ends when the last trains are in.

A change of number is rarer: 80,000 train services, or 2 in 100.

## What goes wrong

- **Counting by the clock.** Friday 31 October had 6,318 train services, and 171 of them started after midnight. Count by the calendar, and
  those move to Saturday, and to November.
- **Friday night.** Trains at half past midnight on Saturday carry the people who went out on Friday. By service date they are with Friday,
  where you want them.
- **Counting train numbers.** The Intercity above would count as two trains. Count train services.
- **Comparing with disruptions.** A [[Disruption]] has no service date. One that starts at 0:20 has the new day as its date, while the trains
  it stops still have the old one.

## Which day do I use?

| Your question | Use |
|---|---|
| How many trains ran on a day, or in a month? | the service date |
| How late were Friday's trains? | the service date |
| How busy is a station between midnight and one? | the time at the stop |
| Which trains did a disruption hit? | the time at the stop |

You find both in the table [Train stop](https://mluttikh.github.io/dutch-rail-mart/tables/train-stop.html). Rijden de Treinen gives the same rule for its own files[^rdt].

[^rdt]: Rijden de Treinen, [train archive](https://www.rijdendetreinen.nl/en/open-data/train-archive), under *Service date*.
