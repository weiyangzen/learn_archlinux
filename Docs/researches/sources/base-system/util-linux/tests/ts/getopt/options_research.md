# Research: sources/base-system/util-linux/tests/ts/getopt/options

Source group: `group-009435-1f067fc9d432`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/ts/getopt/basic`

### Purpose
Smoke test for `getopt` end-to-end parsing behavior using a realistic option set (short, long, required args, optional args, positional args). It validates that parsed output can be safely `eval`’d and consumed by a `case` loop.

### Important symbols / configuration
- `TS_TOPDIR`, `TS_DESC="basic"`: test metadata and harness path setup.
- `. "$TS_TOPDIR"/functions.sh`: imports shared test harness helpers.
- `ts_init`, `ts_check_test_command "$TS_CMD_GETOPT"`, `ts_finalize`: lifecycle control.
- `TS_CMD_GETOPT` invocation:
  - Short opts: `-o ab:c::` (`a` no arg, `b` required arg, `c` optional arg).
  - Long opts: `--long a-long,b-long:,c-long::`.
  - Explicit `--` separates getopt’s own flags from tested argv.
- Output channels:
  - Normal expectations appended to `"$TS_OUTPUT"`.
  - Errors appended to `"$TS_ERRLOG"`.

### Dependencies
- Bash runtime (`#!/usr/bin/env bash`).
- util-linux test harness (`functions.sh`) and its environment variables (`TS_CMD_GETOPT`, `TS_OUTPUT`, `TS_ERRLOG`).
- External `getopt` binary under test.

### Integration role
Acts as a baseline behavior test in the `tests/ts/getopt` suite. It demonstrates canonical consumer-side parsing flow (`TEMP=...`, `eval set --`, option dispatch, remainder handling), making it both a validation and usage example.

### Risks / fragility
- Uses `eval set -- "$TEMP"`; safe only if `getopt` quoting is correct. This is exactly what the test is meant to trust/verify.
- Result text is exact-string dependent, so behavior/message formatting changes can break expectations.
- Optional-argument handling (`-c2` vs `--c-long`) is shell- and implementation-sensitive if `getopt` behavior changes.

### Study notes
- Good reference for how util-linux expects enhanced `getopt` output to be consumed.
- Useful to compare against shell-specific quoting tests in `options` for deeper coverage.

---

## `sources/base-system/util-linux/tests/ts/getopt/options`

### Purpose
Comprehensive option-matrix regression script for `getopt`, covering invocation styles, ambiguity handling, quiet modes, shell quoting modes, compatibility env vars, POSIX scanning behavior, and error paths.

### Important symbols / configuration
- `TS_DESC="options"`, `ts_init`, `ts_finalize`: suite wrapper.
- `LANG=C`: forces stable English diagnostics for reproducible text normalization.
- `gnu_getopt_clean()`: post-processing normalizer over `TS_OUTPUT`/`TS_ERRLOG` using `sed --in-place` to reduce platform/message-format variance.
- Extensive `ts_init_subtest ... ts_finalize_subtest` blocks; each subtest:
  - runs `TS_CMD_GETOPT` with scenario-specific flags,
  - appends `exit value: $?`,
  - optionally normalizes output (`gnu_getopt_clean` + targeted `sed` fixes).

### Dependencies
- Bash + GNU/compatible `sed` with `--in-place` support.
- util-linux test harness helpers (`functions.sh`) and per-subtest output management.
- `getopt` under test with enhanced-option support (`-T`, longopts, shell modes, quiet flags, etc.).
- Environment-sensitive branches (`GETOPT_COMPATIBLE`, `POSIXLY_CORRECT`).

### Integration role
Primary behavioral conformance/regression coverage for util-linux `getopt` test suite. It complements `basic` by stress-testing edge cases and compatibility contracts expected by downstream scripts/users.

### Risks / fragility
- Heavy reliance on exact diagnostic strings; normalization mitigates but does not eliminate distro/version drift risk.
- `sed` rewrites are brittle and encode expected phrasing patterns; upstream message changes can cause false failures.
- Multi-line and special-character quoting tests (`bash`/`tcsh`) are sensitive to shell parsing differences.
- Subtests share same output files via append; ordering and cleanup correctness depend on harness behavior.

### Study notes
- Key subtest families to map behavior quickly:
  - Invocation models (`invocation_model_*`),
  - ambiguity/unknowns (`long_option_ambiguous_1`, `unknown_options`),
  - verbosity control (`quiet_*`, `quiet_output_*`),
  - quoting/shell (`*quoting*`, `sh`, `csh`),
  - standards/compatibility (`compatible`, `posix_correctly`, `non-option`).
- `gnu_getopt_clean` is central to understanding why expected outputs may differ from raw command output.

