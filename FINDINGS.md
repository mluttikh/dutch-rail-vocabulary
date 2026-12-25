# Findings

What building this vocabulary told us about its tools. T1, T2 and T8 are fixed in termloom 0.14.1, T10 in 0.14.3 and T6 in 0.15.0. The findings about the data and the tables are in
[dutch-rail-mart](https://github.com/mluttikh/dutch-rail-mart/blob/main/FINDINGS.md).

## termloom

| | What happened | What we did here | What termloom could do |
|---|---|---|---|
| T1 | `termloom init` with a colon in `--description` writes an `ontology.yaml` that no command can read | Quotes, by hand | Quote the text |
| T2 | 63 of the 63 warnings are wrong: a cause "has no code in Cause groups", because its broader term has one. But the cause has a code in its own system | Nothing. We live with the warnings | Not warn when the term has a code in another system |
| T3 | A spreadsheet with codes is refused until the code system exists. The message doesn't say how to make one, and there is no command for it, only the editor | Wrote the four systems by hand | A command, or let the import make them |
| T4 | A spreadsheet has no column for links to other vocabularies, and the Python API has no edit for them | A script on the Turtle files | A column, and an edit |
| T5 | A link to another vocabulary shows as a bare address, unless we keep a copy of that vocabulary. The copy holds its texts, so its license comes along | Bare addresses | Keep only the names of the terms we link to |
| T6 | The website doesn't show the license of the vocabulary | The README, and `dcterms:license` in both modules | Fixed in 0.15.0: `license` and `sources` in `ontology.yaml`, shown on every page and in the downloads |
| T7 | *Source* is for the definition. There is no place to say that a *name* comes from somewhere | The README | Perhaps nothing |
| T8 | The first run on GitHub failed: a module with a steward needs `.github/CODEOWNERS`. `add-module` doesn't write it, and `termloom check` on our computer said nothing | Ran `termloom codeowners` | Write it with the module, or let `check` say so |
| T9 | The 16 operators are terms below *Train operator*, so their pages say "Arriva is a kind of Train operator". It is *one of* them. Individuals would say so, but a code list takes its codes from terms | Lived with the words | Let a term say that it is one of its broader term, not a kind of it. ISO 25964 has this difference |
| T10 | termloom knew version 0.1.0 of the tables, while 0.3.0 was public. So when we retired *Arriva* to see what happens, it didn't say that a table uses it. After `termloom data pull` it did | Pulled 0.4.0, and added the workflow that looks every Monday | Fixed in 0.14.3: `termloom data pull --check` says it, and so do `termloom doctor` and the workflow |

## varda

These are with the others, in [dutch-rail-mart](https://github.com/mluttikh/dutch-rail-mart/blob/main/FINDINGS.md).

## The words themselves

- **Two causes have the same English name in the source.** *Beschadigde spoorbrug* (hit by a lorry) and *defecte
  spoorbrug* (a fault) are both "damaged railway bridge". Here they have two names.
- **Four pairs are one cause.** *Defecte trein* and *defecte treinen*, for example. Each pair became one term with
  two codes. Tables keep both codes, so nothing gets lost.
- **"Service number" isn't a train number here.** It was another name of *Train number*, until varda proposed that term for
  the column `service_number`, which is the source's own number for one train on one day. A comparison with real tables
  finds what reading the list doesn't.
