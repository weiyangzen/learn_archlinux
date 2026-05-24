# Research: sources/base-system/shadow/tests/usertools/useradd/25_useradd_usage-s_invalid3/data/usage.out

Source group: `group-007796-d7ca0ba9815a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/25_useradd_usage-s_invalid3/data/usage.out`

**Purpose**
- Golden-output fixture for a `useradd` negative test case (`-s` invalid shell input).
- Captures the exact stderr/user-facing diagnostic expected from `useradd`.

**Important symbols / configuration**
- Literal expected line:
  - `useradd: invalid shell 'home/nobody'`
- Key value under test: shell argument `home/nobody` (not accepted as valid).

**Dependencies**
- Depends on `useradd` error-message behavior being stable for this invalid-shell scenario.
- Used by the surrounding test harness for output comparison (string match).

**Integration role**
- Acts as the assertion source for the test case `25_useradd_usage-s_invalid3`.
- Verifies CLI validation and error reporting quality for invalid `-s` values.

**Risks**
- Fragile against message wording/punctuation changes, localization, or formatting changes.
- If upstream validation rules or diagnostics change, this fixture can fail even if behavior is still functionally correct.

**Study notes**
- This fixture validates UX-level contract (exact error text), not just exit status.
- The tested invalid shell string suggests path-format validation is part of `useradd` shell checks.

