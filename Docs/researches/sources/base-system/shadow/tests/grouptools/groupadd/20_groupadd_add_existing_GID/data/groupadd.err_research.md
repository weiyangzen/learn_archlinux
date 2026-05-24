# Research: sources/base-system/shadow/tests/grouptools/groupadd/20_groupadd_add_existing_GID/data/groupadd.err

Source group: `group-006089-ebf61aabf273`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/20_groupadd_add_existing_GID/data/groupadd.err`

**Purpose**
- Expected `stderr` fixture for a negative `groupadd` test: attempting to create a group with an already-used GID must fail.

**Important symbols / configuration**
- Exact error text:
  - `groupadd: GID '1000' already exists`
- Key semantic token is `GID '1000'` (conflict target).
- Implies the test setup pre-creates or assumes an existing group entry with GID `1000`.

**Dependencies**
- `groupadd` behavior from `shadow` grouptools.
- System/group database resolution logic (typically `/etc/group` or NSS backend in test harness).
- Test harness compares command stderr against this fixture (likely exact or near-exact match).

**Integration role**
- Works with test case `20_groupadd_add_existing_GID` as the authoritative failure message for assertion.
- Validates duplicate-GID detection and user-facing diagnostics.

**Risks**
- Brittle if message wording/punctuation changes upstream.
- Locale/i18n can break strict-text assertions if tests are not pinned to `C` locale.
- Backend differences (NSS/environment) may alter failure path in non-hermetic runs.

**Study notes**
- This file is not logic; it encodes expected UX/error contract.
- When debugging test failures here, first check:
  1. Locale/environment normalization.
  2. Whether GID `1000` is reliably pre-existing in test setup.
  3. Whether stderr matching is exact-string vs pattern-based.

