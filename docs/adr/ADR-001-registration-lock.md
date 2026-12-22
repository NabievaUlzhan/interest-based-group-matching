# ADR-001: Lock the event row during registration

**Status:** proposed, supported by the PoC on 23 December 2026; team approval pending
**Requirements:** FR-09, NFR-05, BR-02 to BR-05, SC-7. **Risk:** RK-03

## Issue

Two people can ask for the last place at the same moment. If both requests count the registrations before either one is saved, both see a free place and the event is oversold. A user can also press the button twice.

## Criteria

1. Never more registrations than places, never two for one user (required).
2. No unexpected errors for the user (required).
3. Easy to explain and test.
4. At most 2 seconds for 95% of requests (SC-5).

## Alternatives

| Option | Result in the PoC | Assessment |
|---|---|---|
| A. Check, then insert | Oversold in 30 of 30 rounds, up to 45 registrations for 10 places; 518 database errors on repeated requests | Rejected: fails criteria 1 and 2 |
| B. Lock the event row (`SELECT ... FOR UPDATE`) | 0 wrong counts, 0 errors, 0 retries, p95 28.0 ms | **Selected** |
| C. SERIALIZABLE transactions with retry | 0 wrong counts, 0 errors, but 7,559 retries, p95 293.5 ms | Correct, but needs retry code and does more work |
| D. Counter column with a conditional update | Not measured | Feasible; the counter is a second copy of the truth and can differ from the rows |

## Decision

Option B. `registration.register()` and `registration.cancel()` lock the event first, then check the start time, the user's own row and the number of registrations. The primary key `(user_id, event_id)` stays as a second protection.

## Consequences

- Good: the rule is in one place, in about 15 lines, and needs no retries.
- Cost: requests for the **same** event wait for each other. Different events do not affect each other.
- Every future change of registrations or capacity must take the same lock. When organizers can edit the capacity (PB-07), that code must lock the event too.
- Review this decision if one event must accept many hundreds of requests per second. This is far above our target.
