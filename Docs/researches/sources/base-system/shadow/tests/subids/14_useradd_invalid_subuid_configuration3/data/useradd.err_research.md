# Research: sources/base-system/shadow/tests/subids/14_useradd_invalid_subuid_configuration3/data/useradd.err

Source group: `group-007033-370902fdb461`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/14_useradd_invalid_subuid_configuration3/data/useradd.err`

**Purpose**
- Captures the expected `stderr` output for a negative test case where `useradd` is run with an invalid subordinate UID configuration.

**Important symbols / configuration**
- `SUB_UID_MIN (100000)`
- `SUB_UID_MAX (100000)`
- `SUB_UID_COUNT (2)`
- These values are internally inconsistent for allocation (`MIN == MAX` but `COUNT > 1`), so `useradd` reports invalid config and fails subordinate UID creation.

**Dependencies**
- Tied to `shadow` test harness behavior for `useradd` and subordinate ID (`subuid`) validation.
- Depends on exact error-string matching in the surrounding test framework (likely golden-file comparison).

**Integration role**
- Acts as a golden error fixture in `tests/subids/14_useradd_invalid_subuid_configuration3`.
- Verifies that invalid `SUB_UID_*` settings are detected and surfaced with a specific diagnostic, then hard-fail with:
  - `can't create subordinate user IDs`

**Risks**
- Fragile to upstream wording changes, punctuation changes, or localization of error messages.
- If error text changes without fixture updates, test failures may occur despite correct functional behavior.

**Study notes**
- This file encodes behavior expectations, not logic.
- When debugging related failures, compare runtime stderr ordering/content against these two lines first.
- Indicates validation is done before subordinate UID allocation proceeds.

