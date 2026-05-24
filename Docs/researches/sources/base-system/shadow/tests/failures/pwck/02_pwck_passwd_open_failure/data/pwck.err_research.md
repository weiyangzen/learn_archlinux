# Research: sources/base-system/shadow/tests/failures/pwck/02_pwck_passwd_open_failure/data/pwck.err

Source group: `group-005413-b57ebd0109c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/pwck/02_pwck_passwd_open_failure/data/pwck.err`

**Purpose**
- This is an expected-error fixture for a `pwck` failure test where opening `data/passwd` should fail.
- It records the stderr text the test harness likely matches against.

**Important symbols / configuration**
- Literal lines:
  - `open FAILURE data/passwd 2 ...`
  - `pwck: cannot open data/passwd`
- `2` strongly suggests `ENOENT` (missing file), but the file only provides output text, not explicit errno mapping logic.

**Dependencies**
- Depends on the `pwck` binary output format and wording.
- Depends on test harness behavior (exact-match vs pattern-match on stderr).
- Depends on test setup ensuring `data/passwd` is unavailable/unopenable.

**Integration role**
- Part of `tests/failures/pwck/...` negative-path validation.
- Ensures the suite checks that `pwck` reports file-open failure in expected form.

**Risks**
- Brittle if `pwck` message text changes across versions, locales, or distro patches.
- Locale/i18n can break exact string comparisons if tests are not pinned to `C` locale.
- If harness expects exact spacing/punctuation, minor formatting changes may cause false failures.

**Study notes**
- Confirm whether the harness uses strict diff or regex-like matching.
- Check companion files in this test case (input/setup/exit-code expectations) to verify intended failure mode (`ENOENT` vs permission failure).
- If portability issues appear, consider matching stable substrings (`cannot open data/passwd`) instead of full line text.

