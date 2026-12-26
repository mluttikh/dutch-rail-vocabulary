---
title: When is a train on time?
about:
  - delay
  - arrival-delay
  - cancellation
summary: Why the same trains can be 85% or 95% on time, and the three choices to make before you count.
aliases:
  - Punctuality
credit: "Own figures: Dutch rail mart, made from the open data of Rijden de Treinen (CC BY 4.0)."
---
# When is a train on time?

A [[delay]] is a number of minutes. Whether a train was *on time* isn't in the data: you decide that
with three choices. Together they make the difference between 85% and 95% for the same trains.

## Choice 1: how many minutes still count as on time?

No limit is right for every question. These are all arrivals of trains in 2025, without the cancelled ones:

| Less than | Share of the arrivals |
|---|---:|
| 3 minutes late | 90.5% |
| 5 minutes late | 95.2% |
| 10 minutes late | 98.3% |
| 15 minutes late | 99.2% |

So never write "95% on time" without the limit.

## Choice 2: what do you do with cancelled trains?

A cancelled stop has no [[arrival-delay|arrival delay]], because the train never came. In 2025 that was true for 5.7%
of the planned arrivals. With a limit of 5 minutes you get:

| Cancelled arrivals | On time in 2025 |
|---|---:|
| left out | 95.2% |
| counted as late | 89.7% |
| counted as a delay of 0, by mistake | 95.5% |

> [!warning] The mistake is easy to make
> The source writes a delay of 0 for a cancelled stop. Take an average without looking, and each train that
> never came makes the railway look better.

The usual way is to leave them out, and to give the share of cancelled arrivals beside it:

$$
\text{on time} = \frac{\text{arrivals below the limit}}{\text{arrivals that took place}}
$$

## Choice 3: do you count trains or passengers?

Everything above counts *arrivals*: a full intercity in the rush hour weighs as much as a nearly empty train at
night. NS counts *journeys* of passengers: the share that arrives at its destination with less than so many
minutes of delay[^ns2024]. That can be much worse. A train that is 4 minutes late may make you miss a connection, and
then you are half an hour late.

## The official figures changed their limit

| Year | Limits | Journeys on time |
|---|---|---:|
| 2024[^ns2024] | 5 minutes | 89.4% |
| | 15 minutes | 97.1% |
| 2025[^ns2025] | 3 minutes | 85.5% |
| | 10 minutes | 95.3% |

From 89.4% to 85.5% looks like a bad year. It isn't: the limit became stricter. With the same limit, our own count
of arrivals went up, from 94.3% in 2024 to 95.2% in 2025.

> [!note] These are different counts
> The official figures are for passengers on the main network, which NS runs. Ours are for the arrivals of all
> trains of all operators. Don't put the two in one chart.

## What to write beside a figure

1. The limit, in minutes.
2. What happened with cancelled trains.
3. Trains or passengers, and which operators.
4. The period.

A last limit of this data: a delay of 0 can also be a train that was early. The source doesn't tell the two apart.

[^ns2024]: NS, [Jaarverantwoording 2024](https://zoek.officielebekendmakingen.nl/blg-1195009.pdf), in Dutch.
[^ns2025]: NS, [Jaarverantwoording 2025](https://zoek.officielebekendmakingen.nl/blg-1249855.pdf), in Dutch.
