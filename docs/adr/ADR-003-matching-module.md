# ADR-003: Calculate suggestions on request, behind one function

**Status:** accepted by the team on 23 December 2026
**Requirements:** FR-06, NFR-02, NFR-08, BR-08, SC-2. **Risk:** RK-01

## Issue

The ranking method will be selected only after the rating study. The application needs suggestions now, and the later change must be small. We also have to decide when the scores are calculated.

## Criteria

1. The method can be changed without changing the API or the web client (required).
2. The study and the application run the same ranking code (required).
3. New interests change the suggestions immediately.
4. Few moving parts for three developers.

## Alternatives

| Option | For | Against |
|---|---|---|
| A. Calculate on request inside the backend | Always current; same function in study and application | Work grows with the number of groups |
| B. Calculate in the background and store the scores | Fast reading | Needs a scheduler and rules for outdated scores |
| C. Separate matching service | Can be scaled alone | Second deployment and network errors; not needed for tens of groups |

## Decision

Option A. `matching.suggest(interests, groups, method)` hides three methods: `jaccard`, `tfidf_tags` and `tfidf_text`. The setting `MATCHING_METHOD` selects one. **Jaccard, the baseline, is the default until the study is done**, because the decision rule in `docs/evaluation-plan.md`, Section 8.5, selects it unless TF-IDF is clearly better.

## Consequences

- Good: both formulas reproduce the worked example in `docs/evaluation-plan.md`, Section 8.4 (AT-07).
- TF-IDF is fitted again on every request. This is acceptable for the planned 30 groups. If the measured time of this endpoint exceeds 2 seconds, we keep the fitted matrix in memory.
- The application must not claim that suggestions are "personalized" before SC-2 is measured.
