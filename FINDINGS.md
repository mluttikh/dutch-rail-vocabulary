# Findings

What building this vocabulary told us about its tools. The findings about the data and the tables are in
[dutch-rail-mart](https://github.com/mluttikh/dutch-rail-mart/blob/main/FINDINGS.md).

## termloom

| | What happened | What we did here | What termloom could do |
|---|---|---|---|
| T1 | `termloom init` with a colon in `--description` writes an `ontology.yaml` that no command can read | Quotes, by hand | Quote the text |
| T2 | 63 of the 63 warnings are wrong: a cause "has no code in Cause groups", because its broader term has one. But the cause has a code in its own system | Nothing. We live with the warnings | Not warn when the term has a code in another system |
| T3 | A spreadsheet with codes is refused until the code system exists. The message doesn't say how to make one, and there is no command for it, only the editor | Wrote the four systems by hand | A command, or let the import make them |
| T4 | A spreadsheet has no column for links to other vocabularies, and the Python API has no edit for them | A script on the Turtle files | A column, and an edit |
| T5 | A link to another vocabulary shows as a bare address, unless we keep a copy of that vocabulary. The copy holds its texts, so its license comes along | Bare addresses | Keep only the names of the terms we link to |
| T6 | The website doesn't show the license of the vocabulary | The README, and `dcterms:license` in both modules | A setting, shown at the downloads |
| T7 | *Source* is for the definition. There is no place to say that a *name* comes from somewhere | The README | Perhaps nothing |
| T8 | The first run on GitHub failed: a module with a steward needs `.github/CODEOWNERS`. `add-module` doesn't write it, and `termloom check` on our computer said nothing | Ran `termloom codeowners` | Write it with the module, or let `check` say so |

## varda

| | What happened | What varda could do |
|---|---|---|
| V1 | `varda bind enums rail:cause` finds codes in two systems and explains how to choose in `varda.yaml`, not that `--system` exists | Name the option |
| V2 | A code list that is already there can't be linked to a term with a command: "there already is a code list" | Offer to link it |

## The words themselves

- **Two causes have the same English name in the source.** *Beschadigde spoorbrug* (hit by a lorry) and *defecte
  spoorbrug* (a fault) are both "damaged railway bridge". Here they have two names.
- **Four pairs are one cause.** *Defecte trein* and *defecte treinen*, for example. Each pair became one term with
  two codes. Tables keep both codes, so nothing gets lost.
