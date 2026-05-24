# Research: sources/base-system/shadow/tests/failures/pwconv/02_pwconv_open_shadow_failure/data/pwconv.err

Source group: `group-005440-d23c92560002`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/pwconv/02_pwconv_open_shadow_failure/data/pwconv.err`

**Purpose**
- Test fixture capturing expected stderr output when `pwconv` fails to open `/etc/shadow` (errno `2`, i.e. missing file).
- Used by a failure-path test to verify user-facing diagnostics.

**Important symbols / configuration**
- `open FAILURE /etc/shadow 2 ...`: Harness-level trace line indicating forced/observed open failure with error code `2`.
- `pwconv: cannot open /etc/shadow`: Program error message expected from `pwconv`.
- Path is hardcoded to `/etc/shadow`, so behavior is tied to standard shadow file location assumptions.

**Dependencies**
- Depends on test harness behavior that emits `open FAILURE ...` lines.
- Depends on `pwconv` emitting stable stderr wording for this error case.
- Implicit dependency on POSIX errno semantics (`2` = `ENOENT`).

**Integration role**
- Serves as a golden-output file in `tests/failures/pwconv/...`, likely compared verbatim against actual stderr during test execution.
- Validates both low-level failure injection visibility and high-level tool diagnostic quality.

**Risks**
- Brittle to message text changes (localization, punctuation, wording updates).
- Brittle to path changes if `pwconv` gains configurable shadow path handling.
- If errno rendering format changes in harness, first line may fail despite equivalent behavior.

**Study notes**
- When debugging test failures here, check:
  1. Whether stderr comparison is exact or normalized.
  2. Whether locale is forced (`LC_ALL=C`) in test environment.
  3. Whether harness and `pwconv` outputs are both intentionally asserted, or one is incidental noise.

