# Changelog

The releases of this vocabulary, newest first (written by `termloom release prepare`).

## 0.6.0 (2026-12-28)

**Three definitions are more exact.** A *Stop* is now what one train does at a station, and no longer a kind of station. A *Station* is the facility with its
platforms, not only the place. A *Train operator* is who runs the train according to the travel information, because a brand such as Blauwnet is a name, and can't run a train itself.
The identifiers and the rules are the same, so data that uses them stays right.

Also new since 0.5.0: articles about delays, disruptions and causes, and a page for each source. That is why the source of many terms changed below: it is
the same source, now with a page of its own.

33 changes since 0.5.0: 0 new, 33 changed, 0 removed.

### Changed

- **Affected station** (`rail:affected-station`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/disruptions* to *rail:sources/disruption-files*.
- **Arrival** (`rail:arrival`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/train-archive* to *rail:sources/train-archive*.
- **Arrival delay** (`rail:arrival-delay`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/train-archive* to *rail:sources/train-archive*.
- **Cancellation** (`rail:cancellation`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/train-archive* to *rail:sources/train-archive*.
- **Cause** (`rail:cause`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/disruptions* to *rail:sources/disruption-files*.
- **Communicated cause** (`rail:communicated-cause`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/disruptions* to *rail:sources/disruption-files*.
- **Delay** (`rail:delay`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/train-archive* to *rail:sources/train-archive*.
- **Departure** (`rail:departure`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/train-archive* to *rail:sources/train-archive*.
- **Departure delay** (`rail:departure-delay`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/train-archive* to *rail:sources/train-archive*.
- **Disruption** (`rail:disruption`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/disruptions* to *rail:sources/disruption-files*.
- **Disruption duration** (`rail:disruption-duration`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/disruptions* to *rail:sources/disruption-files*.
- **Event station** (`rail:event-station`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/stations* to *rail:sources/stations-list*.
- **Fast train junction** (`rail:fast-train-junction`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/stations* to *rail:sources/stations-list*.
- **Fast train station** (`rail:fast-train-station`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/stations* to *rail:sources/stations-list*.
- **Intercity junction** (`rail:intercity-junction`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/stations* to *rail:sources/stations-list*.
- **Intercity station** (`rail:intercity-station`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/stations* to *rail:sources/stations-list*.
- **Local train junction** (`rail:local-train-junction`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/stations* to *rail:sources/stations-list*.
- **Local train station** (`rail:local-train-station`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/stations* to *rail:sources/stations-list*.
- **Mega station** (`rail:mega-station`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/stations* to *rail:sources/stations-list*.
- **Train operator** (`railo:Operator`): added the definitions "Who runs a train service according to the travel information: a company, or a brand that companies use together." (en), "Wie volgens de reisinformatie een treinrit uitvoert: een bedrijf, of een merk dat bedrijven samen gebruiken." (nl) and removed the definitions "Het bedrijf, of het merk van meer bedrijven, dat een treinrit uitvoert." (nl), "The company, or the brand of several companies, that runs a train service." (en).
- **Station** (`railo:Station`): added the definitions "A facility on the railway, with one or more platforms, where passengers get on and off trains." (en), "Een voorziening aan het spoor, met een of meer perrons, waar reizigers in en uit treinen stappen." (nl) and removed the definitions "A place where trains stop to let passengers get on and off." (en), "Een plaats waar treinen stoppen om reizigers te laten in- en uitstappen." (nl).
- **Stop** (`railo:Stop`): added the definitions "Eén geplande halte van een treinrit op een station, met de tijden en het spoor daar." (nl), "One planned call of a train service at a station, with the times and the platform there." (en) and removed the definitions "A station in the timetable of one train service, with the times and the platform there." (en), "Een station in de dienstregeling van één treinrit, met de tijden en het spoor daar." (nl).
- **Platform** (`rail:platform`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/train-archive* to *rail:sources/train-archive*.
- **Service date** (`rail:service-date`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/train-archive* to *rail:sources/train-archive*.
- **Station** (`rail:station`): added the definitions "A facility on the railway, with one or more platforms, where passengers get on and off trains." (en), "Een voorziening aan het spoor, met een of meer perrons, waar reizigers in en uit treinen stappen." (nl) and removed the definitions "A place where trains stop to let passengers get on and off." (en), "Een plaats waar treinen stoppen om reizigers te laten in- en uitstappen." (nl).
- **Station code** (`rail:station-code`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/stations* to *rail:sources/stations-list*.
- **Station type** (`rail:station-type`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/stations* to *rail:sources/stations-list*.
- **Statistical cause** (`rail:statistical-cause`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/disruptions* to *rail:sources/disruption-files*.
- **Stop** (`rail:stop`): added the definitions "Eén geplande halte van een treinrit op een station, met de tijden en het spoor daar." (nl), "One planned call of a train service at a station, with the times and the platform there." (en) and removed the definitions "A station in the timetable of one train service, with the times and the platform there." (en), "Een station in de dienstregeling van één treinrit, met de tijden en het spoor daar." (nl); the source changed from *https://www.rijdendetreinen.nl/en/open-data/train-archive* to *rail:sources/train-archive*.
- **Train number** (`rail:train-number`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/train-archive* to *rail:sources/train-archive*.
- **Train operator** (`rail:train-operator`): added the definitions "Who runs a train service according to the travel information: a company, or a brand that companies use together." (en), "Wie volgens de reisinformatie een treinrit uitvoert: een bedrijf, of een merk dat bedrijven samen gebruiken." (nl) and removed the definitions "Het bedrijf, of het merk van meer bedrijven, dat een treinrit uitvoert." (nl), "The company, or the brand of several companies, that runs a train service." (en); the source changed from *https://www.rijdendetreinen.nl/en/open-data/train-archive* to *rail:sources/train-archive*.
- **Train service** (`rail:train-service`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/train-archive* to *rail:sources/train-archive*.
- **Train type** (`rail:train-type`): the source changed from *https://www.rijdendetreinen.nl/en/open-data/train-archive* to *rail:sources/train-archive*.

## 0.5.0 (2026-12-26)

40 changes since 0.4.0: 40 new, 0 changed, 0 removed.

### New

- New class **Brand** (`railo:Brand`), a kind of *Train operator*: A name under which one or more companies run trains, such as Blauwnet.
- New class **Cause** (`railo:Cause`): What brought about a disruption.
- New class **Company** (`railo:Company`), a kind of *Train operator*: A train operator that is one company, such as NS.
- New class **Disruption** (`railo:Disruption`): A problem on the railway that makes several trains late or cancelled, and that passengers are told about.
- New class **Train operator** (`railo:Operator`): The company, or the brand of several companies, that runs a train service.
- New class **Replacement service** (`railo:ReplacementService`): A train service that a bus, a taxi bus or a metro runs in place of a train.
- New class **Station** (`railo:Station`): A place where trains stop to let passengers get on and off.
- New class **Stop** (`railo:Stop`): A station in the timetable of one train service, with the times and the platform there.
- New class **Train service** (`railo:TrainService`): One run of a train along its stops on one service date.
- New class **Train type** (`railo:TrainType`): The kind of service that a train offers, by how often it stops and how far it goes.
- New property **affects station** (`railo:affectsStation`): A station on the part of the railway where the disruption is.
- New property **arrival delay** (`railo:arrivalDelay`): The minutes between the planned and the real arrival.
- New property **at station** (`railo:atStation`): The station where the train service stops.
- New property **departure delay** (`railo:departureDelay`): The minutes between the planned and the real departure.
- New property **ended at** (`railo:endedAt`): The moment at which the disruption is over.
- New property **has cause** (`railo:hasCause`): What brought about the disruption, whether it was told to passengers or worked out later.
- New property **has communicated cause** (`railo:hasCommunicatedCause`): The last cause of the disruption that passengers were told.
- New property **has statistical cause** (`railo:hasStatisticalCause`): The most precise cause given during the disruption, kept for counting.
- New property **has train type** (`railo:hasTrainType`): The kind of service that the train offers.
- New property **part of service** (`railo:partOfService`): The train service that the stop belongs to.
- New property **run by** (`railo:runBy`): The company or the brand that runs the train service.
- New property **runs under brand** (`railo:runsUnderBrand`): A brand that is on trains this company runs.
- New property **started at** (`railo:startedAt`): The moment from which passengers are told about the disruption.
- New property **uses vehicle** (`railo:usesVehicle`): What passengers travel in, as one of the terms below Vehicle.
- New individual **Arriva** (`railid:arriva`): A company that runs regional trains and buses in several parts of the Netherlands.
- New individual **Blauwnet** (`railid:blauwnet`): A brand for regional public transport in the east of the Netherlands.
- New individual **Breng** (`railid:breng`): A brand for public transport around Arnhem and Nijmegen. It had trains between Arnhem and Doetinchem until December 2025.
- New individual **DB** (`railid:db`): The national railway company of Germany. Some of its regional trains cross the border.
- New individual **Eurobahn** (`railid:eurobahn`): A German company for regional trains, some of which cross the border to the Netherlands.
- New individual **European Sleeper** (`railid:european-sleeper`): A company that runs night trains between several countries in Europe.
- New individual **Keolis** (`railid:keolis`): A company that runs regional trains and buses in the Netherlands.
- New individual **NMBS** (`railid:nmbs`): The national railway company of Belgium.
- New individual **NS** (`railid:ns`): The largest passenger railway company of the Netherlands, owned by the state.
- New individual **NS International** (`railid:ns-international`): The part of NS for trains to other countries, such as the Eurostar, ICE and EuroCity.
- New individual **Qbuzz** (`railid:qbuzz`): A company that runs regional trains and buses in the Netherlands.
- New individual **R-net** (`railid:r-net`): A brand for regional public transport in the Randstad and around it. NS and Qbuzz run its trains.
- New individual **RRReis** (`railid:rrreis`): A brand for regional public transport in the middle and east of the Netherlands.
- New individual **TCS** (`railid:tcs`): A company that runs trains between Venlo and Mönchengladbach.
- New individual **VIAS** (`railid:vias`): A German company for regional trains, some of which cross the border to the Netherlands.
- New individual **ZLSM** (`railid:zlsm`): A museum railway with steam trains in the south of Limburg.

## 0.4.0 (2026-12-25)

17 changes since 0.3.0: 17 new, 0 changed, 0 removed.

### New

- New term **Arriva** (`rail:arriva`), a kind of *Train operator*: A company that runs regional trains and buses in several parts of the Netherlands.
- New term **Blauwnet** (`rail:blauwnet`), a kind of *Train operator*: A brand for regional public transport in the east of the Netherlands. Arriva and Keolis run its trains.
- New term **Breng** (`rail:breng`), a kind of *Train operator*: A brand for public transport around Arnhem and Nijmegen. It had trains between Arnhem and Doetinchem until December 2025.
- New term **DB** (`rail:db`), a kind of *Train operator*: The national railway company of Germany. Some of its regional trains cross the border.
- New term **Eurobahn** (`rail:eurobahn`), a kind of *Train operator*: A German company for regional trains, some of which cross the border to the Netherlands.
- New term **European Sleeper** (`rail:european-sleeper`), a kind of *Train operator*: A company that runs night trains between several countries in Europe.
- New term **Keolis** (`rail:keolis`), a kind of *Train operator*: A company that runs regional trains and buses in the Netherlands.
- New term **NMBS** (`rail:nmbs`), a kind of *Train operator*: The national railway company of Belgium.
- New term **NS** (`rail:ns`), a kind of *Train operator*: The largest passenger railway company of the Netherlands, owned by the state.
- New term **NS International** (`rail:ns-international`), a kind of *Train operator*: The part of NS for trains to other countries, such as the Eurostar, ICE and EuroCity.
- New resource **Operators** (`rail:operator-codes`): One name for each train operator, that stays the same. The source changes its names, so these are our own.
- New term **Qbuzz** (`rail:qbuzz`), a kind of *Train operator*: A company that runs regional trains and buses in the Netherlands.
- New term **R-net** (`rail:r-net`), a kind of *Train operator*: A brand for regional public transport in the Randstad and around it. NS and Qbuzz run its trains.
- New term **RRReis** (`rail:rrreis`), a kind of *Train operator*: A brand for regional public transport in the middle and east of the Netherlands.
- New term **TCS** (`rail:tcs`), a kind of *Train operator*: A company that runs trains between Venlo and Mönchengladbach.
- New term **VIAS** (`rail:vias`), a kind of *Train operator*: A German company for regional trains, some of which cross the border to the Netherlands.
- New term **ZLSM** (`rail:zlsm`), a kind of *Train operator*: A museum railway with steam trains in the south of Limburg.

## 0.3.0 (2026-12-25)

2 changes since 0.2.0: 1 new, 1 changed, 0 removed.

### New

- New term **Metro** (`rail:metro`), a kind of *Vehicle*: A vehicle on a city's own rail network. It is in the railway timetable only where it runs in place of a train.

### Changed

- **Train number** (`rail:train-number`): removed the other name "service number" (en).

## 0.2.0 (2026-12-25)

3 changes since 0.1.0: 3 new, 0 changed, 0 removed.

### New

- New term **End of a disruption** (`rail:disruption-end`): The moment at which a disruption is over.
- New term **Start of a disruption** (`rail:disruption-start`): The moment from which passengers are told about a disruption.
- New term **Train line** (`rail:train-line`): A route between two or more stations that trains run along under one name.

## 0.1.0 (2026-12-25)

The first release: 115 terms, in the modules *Trains and stations*, *Disruptions and causes*.

All terms are drafts: nobody who knows railways has checked the definitions yet. Until 1.0.0, names and
definitions can still change.
