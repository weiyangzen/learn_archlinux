# Research: sources/base-system/shadow/tests/usertools/useradd/19_useradd_usage-K_invalid1/data/usage.out

Source group: `group-007772-35d831208c72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/19_useradd_usage-K_invalid1/data/usage.out`

**Purpose**
- Captures expected stderr/usage output for a negative `useradd` test case where `-K` is passed in an invalid form.
- Verifies that `useradd` enforces the `KEY=VALUE` syntax contract for `-K`.

**Important symbols/configuration**
- Message under test: `useradd: -K requires KEY=VALUE`
- Implied option contract: `-K <KEY=VALUE>` (not just `-K KEY` or malformed input).

**Dependencies**
- Depends on `useradd` runtime behavior and exact diagnostic text emitted by the Shadow `useradd` implementation.
- Depends on the test harness comparing actual output against this fixture (`usage.out`).

**Integration role**
- Acts as a golden-output artifact in the `19_useradd_usage-K_invalid1` test scenario.
- Helps guard CLI argument validation and user-facing error reporting consistency.

**Risks**
- Fragile to wording changes, localization, punctuation, or prefix formatting changes in `useradd` diagnostics.
- If tests are strict string matches, harmless upstream text refactors can cause false failures.

**Study notes**
- This fixture indicates the suite tests not only exit/failure behavior but exact UX-level error messaging.
- When modifying `useradd` argument parsing, update this fixture only if message semantics intentionally change.

