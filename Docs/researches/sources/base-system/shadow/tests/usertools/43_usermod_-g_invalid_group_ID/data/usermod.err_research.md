# Research: sources/base-system/shadow/tests/usertools/43_usermod_-g_invalid_group_ID/data/usermod.err

Source group: `group-007481-7e76075042a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/43_usermod_-g_invalid_group_ID/data/usermod.err`

**Purpose**
- Expected `stderr` fixture for a Shadow `usermod` test case where `-g` is given an invalid/nonexistent group ID.

**Important symbols / configuration**
- Exact expected message:
  - `usermod: group '12345' does not exist`
- The quoted token `'12345'` is the invalid group argument under test.
- Filename and path imply this belongs to test `43_usermod_-g_invalid_group_ID`.

**Dependencies**
- Consumed by the test harness that compares real `usermod` error output against this fixture.
- Depends on stable error-string formatting from the `usermod` implementation (and possibly locale assumptions).

**Integration role**
- Acts as a regression guard for CLI error behavior when setting a primary group to a nonexistent value.
- Verifies user-facing diagnostics, not just exit status.

**Risks**
- Brittle to wording/punctuation/quoting changes in upstream `usermod`.
- Locale-dependent output could break this fixture if tests run outside a fixed `C`/English locale.
- If `12345` unexpectedly exists in a test environment and parsing path changes, test intent may be weakened (though this file itself only captures output).

**Study notes**
- Pair this with the corresponding test driver/input files for this case to confirm:
  - expected exit code,
  - locale setup,
  - whether numeric `-g` is always treated as GID lookup vs name path in this test harness.

