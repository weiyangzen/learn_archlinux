# Research: sources/base-system/shadow/tests/cktools/pwck/30_pwck_NIS_entries/data/pwck.out

Source group: `group-005021-4644b65660fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/pwck/30_pwck_NIS_entries/data/pwck.out`

**Purpose**
- Golden/output fixture for a `pwck` test case (`30_pwck_NIS_entries`) in Shadow’s `cktools` suite.
- Captures expected interactive diagnostics when duplicate passwd/shadow entries and a future password-change timestamp are present, with all prompted deletions answered `No`.

**Important symbols / configuration cues**
- Repeated diagnostics:
  - `duplicate password entry` (for user `foo`)
  - `duplicate shadow password entry` (for `Debian-exim`)
  - `user foo: last password change in the future`
- Interactive prompt pattern:
  - `delete line '...'? No`
- Terminal status:
  - `pwck: no changes` indicates non-modifying run path.

**Dependencies**
- Depends on `pwck` message text and prompt formatting being stable enough for fixture comparison.
- Implicitly depends on paired input fixtures (passwd/shadow data and scripted answers) elsewhere in the same test directory.

**Integration role**
- Used by the test harness as expected stdout/stderr transcript for this scenario.
- Verifies that `pwck`:
  - detects duplicates in both passwd and shadow domains,
  - reports future `last password change`,
  - preserves files when user declines deletions.

**Risks**
- Brittle against upstream wording/punctuation/localization changes in `pwck` output.
- Repeated identical prompt lines for `Debian-exim` suggest behavior that could change if duplicate-handling logic is refactored, causing fixture drift.

**Study notes**
- This fixture documents behavior, not policy: it asserts exact user-visible flow.
- Useful anchor for understanding `pwck` interactive conflict resolution and “no-op after declines” semantics.

