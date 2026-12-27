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
| T9 | The 16 operators are terms below *Train operator*, so their pages say "Arriva is a kind of Train operator". It is *one of* them. Individuals would say so, but a code list takes its codes from terms | Lived with the words. The ontology now also has them as individuals, each linked to its term | Let a term say that it is one of its broader term, not a kind of it. ISO 25964 has this difference |
| T10 | termloom knew version 0.1.0 of the tables, while 0.3.0 was public. So when we retired *Arriva* to see what happens, it didn't say that a table uses it. After `termloom data pull` it did | Pulled 0.4.0, and added the workflow that looks every Monday | Fixed in 0.14.3: `termloom data pull --check` says it, and so do `termloom doctor` and the workflow |

## The ontology

Found while adding classes, properties and individuals, with termloom 0.15.0. All of these but T15 are fixed in 0.16.0.

| | What happened | What we did here | What termloom could do |
|---|---|---|---|
| T11 | **Changes to individuals get lost.** After a trip through Protégé, `termloom split` ignores every individual, also a changed one. With `--allow-delete` it deletes all 16 files, though the individuals are in the file it reads | Nothing | Fixed in 0.16.0: `split` treats individuals like classes, and never ignores what has a file |
| T12 | A trip through Protégé without any change still changes 4 files: the order in a list, and which of two classes says that they never overlap. It also prints 26 lines about what it ignored | Nothing | Fixed in 0.16.0 |
| T13 | A class can say which term it models. An individual can't, in the form and in `add-individual` | Wrote `dcterms:subject` in the 16 files. The website then shows the term, and the tables that hold its code. But it also lists `dcterms:subject` under *Values* | Fixed in 0.16.0 |
| T14 | The guide says to write the test cards first. Then `validate` gives errors, with a wrong reason: "termloom doesn't understand this sentence", for *Arriva is a Company*. The editor says there are 0 errors | Lived with the errors until the model was there | Fixed in 0.16.0 |
| T15 | A rule needs its relation, the relation needs its class, and no command adds a rule to a class that exists. Commands also take a name in one language only | The editor for the rules, a script for the Dutch names | A command that changes a class |
| T16 | `termloom reason` doesn't find the Java of Homebrew on a Mac. It takes Apple's placeholder and stops with "Unable to locate a Java Runtime" | `JAVA_HOME=/opt/homebrew/opt/openjdk` | Fixed in 0.16.0 |
| T17 | The full reasoner finds the mistakes, but two reasons aren't in plain words: "Train operator DisjointUnionOf Brand, Company", and a sentence that stops halfway: "(has train type some." | Nothing | Fixed in 0.16.0 |
| T18 | On *Train operator* the editor proposes to add *Company* as its broader class, because the definition begins with "The company". But *Company* is already a narrower class of it | Didn't click it | Fixed in 0.16.0 |
| T19 | On the website, *Replacement service* "is a top class", though its definition says that it is a train service. And *Blauwnet* is "The value of, for Arriva, Keolis": the name of the relation is missing | Nothing | Fixed in 0.16.0 |
| T20 | The page of an individual says "Your input goes straight to the people who maintain this". But `termloom triage` answers "No known term found", so the steward isn't told | Nothing | Fixed in 0.16.0 |
| T21 | *Start from the rules* makes good checks on data from a class. But a delay of "at least 0 minutes" loses its limit and its kind of value, so a delay of -5 passed | Added both by hand in `shapes/Stop.ttl` | Fixed in 0.16.0: the limits come along, and the form shows them |
| T22 | `termloom validate --data` finds the mistakes in rows, but in raw addresses: "Less than 1 values on <https://…/bad1>-><https://…/atStation>" | Nothing | Fixed in 0.16.0 |

What went well: termloom answered all three questions about operators without a query, all 11 test cards hold, and four
planted mistakes were found. Two of them only by the full reasoner, because they need "or" and "either ... or".

With one real day of trains (28 October 2025: 65,685 stops, 399,794 statements), the full reasoner worked out by itself
which of 200 train services were replacement services: 60, and all were right. The checks on the whole day take 17 seconds, and
found four planted mistakes. In 24 months, each of 4,798,301 train services has one operator and one train type, and each of
12,640 disruptions has a station, as the rules say.

**A trap.** *Which companies run the trains of Blauwnet?* gives Arriva and Keolis. But joined with the train services, all 490
of that day count for both. The ontology says who *can* run them, not who did.

## Articles

Found while writing the first articles, with termloom 0.18.0. All but T34 are repaired in termloom, in
version 0.19.0. The Dutch article says since then what it translates (T25), and that *spoor* is no link (T29).

| | What happened | What we did here | What termloom could do |
|---|---|---|---|
| T23 | `[[Blauwnet]]` leads nowhere: a term and an individual have that name. So do 25 of the 135 terms, with an individual, a class or a property | Links by identifier, such as `[[blauwnet\|Blauwnet]]` | Take the term, when the other one models it |
| T24 | `[[Station]]` leads to the class and `[[station]]` to the term, without a message | Checked each link | The same rule: the term first |
| T25 | An article in two languages counts as two about one subject: "Merge them". The English page of *Delay* shows the Dutch one in full, and the English one as a link | A link from the Dutch article to the English one | Let an article say that it is a translation, and show the reader's language |
| T26 | An assistant that searches gets "No article matches", because every article here is about a draft. The search for terms does say so | Nothing | The same hint |
| T27 | `[[delay\|late]]` in a table is cut in two at the line, and the next cell is lost. No message | A backslash before the line, which works | Keep the link whole |
| T28 | A name chosen from the editor's list becomes `[[blauwnet]]`, and shows without its capital. In one table we got *Broken down train* and *collision* | Wrote the name out | Show the name as the term has it |
| T29 | Names in the text become links by themselves. In Dutch, "het spoor" (the railway) links to *Platform*, whose Dutch name is *Spoor* | Lived with it | A way to say "not this word" |
| T30 | The page of the individual *Blauwnet* doesn't show the article about the term *Blauwnet* | Nothing | Show it there too |
| T31 | A box without a title says "Note" in a Dutch article | Nothing | Use the article's language |
| T32 | The second mention of a footnote shows as [1:1] | Nothing | Show [1] again |
| T33 | The text for a pull request says "Changes the article" for a new one, and "No changes to the content (formatting only)" above it | Nothing | "Adds the article" |
| T34 | Nothing says that the figures in an article are old when there is new data | The period stands with each figure | Not clear yet |

In the 4 articles, 17 links were made from names in the text, and 1 was wrong. Writing one also checked the vocabulary: its usage rule "don't
add up durations" kept a wrong sum out of *Often or long?*. And the website of Blauwnet lists two more companies than our
definition: Eurobahn and DB, for the lines into Germany.

What went well: the editor saved a new article with its picture in one go. Formulas, a diagram, tables and footnotes look right, also on a phone.

### The second round

Found while writing four more, with termloom 0.19.0. T36 to T40 are repaired in termloom, in version 0.20.0, and the articles use
it: the photo has its caption, and the links to the data are short.

| | What happened | What we did here | What termloom could do |
|---|---|---|---|
| T35 | "A modern train stops by itself" got a link to *Stop*, the station in a timetable | `unlinked: [stops]`, which works | Nothing more, or warn when a name is also a common verb |
| T36 | The article for beginners stands below all the terms on the page of its module. In the list of articles it is second, by the alphabet | "Start here" in its summary | Show an article about the whole module at the top of both |
| T37 | The list of articles names only the first subject: *A train that runs past midnight* is "about Service date", though it has four | Nothing | Name them all, or "and 3 more" |
| T38 | A photo by somebody else needs its maker and licence beside it. A picture has no caption, and `credit` is one line for the whole article, at the bottom | A line in italics below the photo, and the maker in `credit` too | A caption and a credit for each picture, and a hint when a photo has none |
| T39 | On a phone a wide table is cut at the edge. It does scroll, but nothing shows that there is more, and rows are high because of a column you can't see | Nothing | A shadow at the edge |
| T40 | A link to a table of the data needs its whole web address, though the website and its search know the tables. `[[Train stop]]` leads to the term *Stop* without a message, because that is another name of it | Whole addresses | A short link to a table, such as `[[data:train-stop]]` |
| T41 | The names in a diagram and in a query are plain text. When a term or a column gets another name, nothing says that they are old | Nothing | Check the names in a diagram; not clear yet for a query |

In these 4 articles, 21 links were made from names in the text, and 1 was wrong (T35).

What went well: links to relations and to other articles, also with a question mark or a comma in the title. The page of each subject shows its
article, also when it has four. The page of a relation does so too.

### When the vocabulary changes

The eight articles were true when we wrote them. To see whether they stay so, we made 30 changes, each in its own copy of this vocabulary,
with termloom 0.20.0: a definition, a name, an identifier, a term that retires or goes away, a table with another name. All but T48
and T49 are repaired in termloom, in version 0.21.0.

| | What happened | What termloom could do |
|---|---|---|
| T42 | `termloom rename` of a relation (*has statistical cause*) didn't change the article about it | Change it, as for a term |
| T43 | *May be out of date* went away without a check: after one corrected word, after `termloom rename`, after the editor's own button *Link [[…]]*, and when a branch was merged late | Take it away only when somebody says that the article still holds |
| T44 | The mark said that the definition of *Delay* changed, but not what it was and what it is now | Show both texts |
| T45 | While you change a term, nothing said which articles explain it. You saw it in the pull request, or not at all | Say it on the form |
| T46 | Some changes make an article wrong without a message: *Tree on the track* moves to the weather causes, there is a tenth group of causes, another range for a relation, Arriva no longer runs under Blauwnet | Name the articles that only link to a term in the pull request |
| T47 | An article got another title. The links to it lead nowhere, and the message doesn't say what it is called now, as it does for a term | Say it |
| T48 | A comma more in a definition marks two articles | Nothing: a check is one click |
| T49 | A new month of data goes unnoticed (this is T34). With December 2025 added, 28 of 42 figures that we counted again are different. The file that the data sends doesn't say which months it has | The data says its period, and an article up to which month its figures go |
| T50 | An article opened by its address in the editor didn't show the mark | Show it when Git has answered |

T41 came back here: `statistical_cause_key` got another name, and nothing said that the query in *Which cause counts?* no longer works. That is
repaired too: `validate` finds old names in diagrams and queries in the history of the vocabulary and the data.

What went well: a change of a name, definition, usage rule or place marked the articles about that term, on the website, in the editor and in
the text for the pull request. A term that retired or was deleted gave a message for every article that links to it. Another synonym
gave none, and neither did a change that was taken back. Most figures name their period, so new data makes them old and not wrong. We
didn't try it in a real pull request on GitHub.

### Sources with a file of their own

With termloom 0.21.0, `termloom sources --all --write` found that 29 terms and 7 articles name the same 12 sources, and gave each a file in `sources/`.
We tried it first in a copy. All three findings are repaired in 0.21.0.

| # | What happened | What helps |
| --- | --- | --- |
| T51 | The Dutch translation of *When is a train on time?* got the mark *May be out of date*: only the way the English article names its sources was different | Compare what an article says, without its sources |
| T52 | A date became harder to read: *2025-11-20*, and it was *20 November 2025* | Write it out |
| T53 | A source got the words of the link as its title, *How it counts*. The page is called *How are disruption statistics calculated?* | `termloom sources --check --titles` takes over the title of the page |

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
