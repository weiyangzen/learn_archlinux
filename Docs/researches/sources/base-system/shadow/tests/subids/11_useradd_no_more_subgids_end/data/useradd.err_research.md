# Research: sources/base-system/shadow/tests/subids/11_useradd_no_more_subgids_end/data/useradd.err

Source group: `group-007021-cbd6f906b636`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/11_useradd_no_more_subgids_end/data/useradd.err`

### Purpose
This file is an expected `stderr` fixture for a Shadow test case where `useradd` cannot allocate a new subordinate GID range (likely because the available range is exhausted).

### Important symbols / configuration
- Contains two exact error lines:
  - `useradd: Can't get unique subordinate GID range`
  - `useradd: can't create subordinate group IDs`
- No code symbols are defined here; the key “API” is exact error text used for test comparison.

### Dependencies
- Depends on `useradd` behavior in Shadow’s subordinate ID allocation path.
- Indirectly tied to subordinate ID config/state (e.g., subgid allocation source and exhaustion conditions), though not defined in this file.

### Integration role
- Acts as golden output for the test `11_useradd_no_more_subgids_end`.
- Validates user-visible failure messaging when subgid allocation fails at range selection and creation stages.

### Risks
- Brittle to wording/capitalization changes in `useradd` error messages.
- Potential locale/i18n sensitivity if tests are not forced to `C` locale.
- Message ordering changes could break test even if behavior is still correct.

### Study notes
- Treat this as behavior contract for failure UX, not logic.
- When updating subid/subgid code, check whether this fixture should change alongside user-facing message updates.
- Useful companion checks: corresponding test driver script and any `subgid` setup fixture for exhaustion scenario.

