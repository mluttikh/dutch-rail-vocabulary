# Replacement service

Class in Trains and stations, draft. Page: https://mluttikh.github.io/dutch-rail-vocabulary/o/ReplacementService.html. IRI: <https://mluttikh.github.io/dutch-rail-vocabulary/def/ontology/ReplacementService>

A train service that a bus, a taxi bus or a metro runs in place of a train.

- Every Replacement service is a Train service.
- Anything that is Train service and (has train type: at least one ((uses vehicle: Bus) or (uses vehicle: Taxi bus) or (uses vehicle: Metro))) is a Replacement service, and the other way round.
- Every Replacement service has train type: exactly 1 Train type (as every Train service).
- Every Replacement service run by: exactly 1 Train operator (as every Train service).
