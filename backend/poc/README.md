# PoC: event registration under simultaneous requests

Linked items: RK-03, ADR-001, FR-09, NFR-05, SC-7. The question, criterion and method below were written before the first run.

## Question

Can one FastAPI and PostgreSQL backend accept simultaneous registrations for the same event without exceeding the capacity and without storing a user twice, and which strategy should we use?

## Success criterion

A strategy is accepted only if, in all 30 rounds of both scenarios:

1. the number of stored registrations equals the expected number exactly (10 of 50 users; 1 for the repeated request);
2. no request ends with an unexpected database error or gives up;
3. the 95th percentile time of one registration is at most 2 seconds (SC-5).

If more than one strategy passes, we choose the one without retry logic, because it is simpler to explain and test.

## Setup and input

| Item | Value |
|---|---|
| Strategies | `no_lock` (check, then insert); `row_lock` (`SELECT ... FOR UPDATE` on the event, the application code itself); `serializable` (same code as `no_lock`, SERIALIZABLE isolation, up to 100 retries) |
| Scenario `many_users` | 50 users request one event with 10 places at the same moment |
| Scenario `same_user` | One user sends the same request 20 times at the same moment |
| Repetition | 30 rounds per strategy and scenario, plus one warm-up round that is not counted |
| Data | Generated accounts and events; no personal data |

All threads wait at a barrier and start together. Every thread has its own database connection. After each round the script counts the rows that are really stored.

## Run

Start the database and install the packages as described in [the backend README](../README.md), then, from `backend/`:

```bash
python -m poc.registration_race
```

The script writes `results/registration_race.json` (environment, settings, summary) and `results/registration_race_rounds.csv` (one line per round). It clears the test database and refuses to run on a database whose name does not end with `_test`.
