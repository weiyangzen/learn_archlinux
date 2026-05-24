# Research: sources/base-system/shadow/tests/usertools/60_userdel_invalid_user/data/userdel.err

Source group: `group-007549-09f4fd02a0e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/60_userdel_invalid_user/data/userdel.err`

**Purpose**
- Golden/fixture stderr output for a negative `userdel` test case where the target account does not exist.

**Important symbols / configuration**
- Exact expected line:
  - `userdel: user 'fooo' does not exist`
- Includes program prefix (`userdel:`), quoted username (`'fooo'`), and wording (`does not exist`), which are all likely assertion-sensitive.

**Dependencies**
- Consumed by the test harness under `tests/usertools/60_userdel_invalid_user` (likely compared against captured stderr from running `userdel fooo`).
- Implicitly depends on locale and message catalog behavior if tests are not forced to `C` locale.

**Integration role**
- Acts as a regression lock for CLI diagnostics and error-path behavior in Shadow’s `userdel` tooling tests.
- Verifies user-facing error semantics for invalid user deletion requests.

**Risks**
- Brittle to minor message text/punctuation/quoting changes.
- Locale differences can cause false failures if test environment is not normalized.
- Trailing newline/whitespace mismatches may fail strict diff-based checks.

**Study notes**
- Confirm whether surrounding test pins `LC_ALL=C`; if not, i18n can destabilize this fixture.
- When updating `userdel` messages, update this fixture in tandem with other `usertools` stderr fixtures.
- Check whether test compares full stderr or substring; current fixture suggests full-line exact match.

