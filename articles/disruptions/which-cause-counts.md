---
about:
  - statistical-cause
  - communicated-cause
  - hasStatisticalCause
  - hasCommunicatedCause
summary: Every disruption has two causes, the one passengers heard last and the one kept for counting. When they differ, and when that matters.
credit: "Own figures: Dutch rail mart, made from the open data of Rijden de Treinen (CC BY 4.0)."
---
# Which cause counts?

On 10 October 2025, at three minutes past five, a train broke down between Groningen and Leeuwarden. The disruption lasted until half past
ten. By then, passengers read another reason: *an earlier disruption*. True, but it no longer says what had happened.

That is why every [[Disruption]] here has two causes:

- the [[communicated-cause|communicated cause]]: the last one that passengers were told. Here, an earlier disruption;
- the [[statistical-cause|statistical cause]]: the most precise one that was given, kept for counting. Here, a broken down train.

```mermaid
flowchart LR
  D["Disruption<br>Groningen - Leeuwarden"]
  D -- has communicated cause --> E[Earlier disruption]
  D -- has statistical cause --> B[Broken down train]
```

## How often do they differ?

Hardly ever: in 69 of the 12,640 disruptions of 2024 and 2025, about 1 in 180.

| What passengers were told last | How often a more precise cause was kept |
|---|---:|
| [[Earlier disruption]] | 62 |
| [[Multiple disruptions]] | 6 |
| [[Cause not yet known]] | 1 |

They are the long ones. Half of these 69 lasted longer than 109 minutes, against 51 minutes for the others. That makes sense:
the longer a disruption lasts, the more chance that its message changes.

## When does the choice matter?

- **For the common causes it doesn't.** Broken down trains, signal failures and collisions change by less than one in a hundred.
- **For the [[logistical-cause|logistical causes]] it does.** By the communicated cause there are 383, by the statistical cause 322.
  Nearly all of that difference is *an earlier disruption*: 96 against 34.
- **For the question what passengers heard**, take the communicated cause. That is what it is for.

> [!tip]
> Count by the statistical cause, unless your question is about the message itself. Name the one you used.

## In the tables

The table [Disruption](https://mluttikh.github.io/dutch-rail-mart/tables/disruption.html) has a column for each. Both point to the
same table with [causes](https://mluttikh.github.io/dutch-rail-mart/tables/cause.html), so a query must choose:

```sql
select cause_name, count(*) as disruptions
from mart.fct_disruption
join mart.dim_cause on dim_cause.cause_key = fct_disruption.statistical_cause_key
group by cause_name
order by disruptions desc
```

In the ontology these are two relations, [[hasStatisticalCause]] and [[hasCommunicatedCause]]. Both are a kind of [[hasCause]]. Asking for
*the* cause of a disruption can therefore give two answers.

## The most precise cause can still be vague

The statistical cause is only as good as the messages were. If *an earlier disruption* was the only reason ever given, that is what is kept: it
happened 34 times. And 548 disruptions have a [[technical-investigation|technical investigation]] as their cause, which says that somebody went to look, but not
what they found.

The website that keeps these messages, Rijden de Treinen, describes both causes[^data] and how it counts them[^how].

[^data]: Rijden de Treinen, [the columns of the disruption files](https://www.rijdendetreinen.nl/en/open-data/disruptions).
[^how]: Rijden de Treinen, [how it counts](https://www.rijdendetreinen.nl/en/statistics/explanation).
