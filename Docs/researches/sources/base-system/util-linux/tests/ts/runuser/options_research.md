# Research: sources/base-system/util-linux/tests/ts/runuser/options

Source group: `group-009488-c41a95e9cced`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/runuser/options`

### Purpose
Bash test script for `runuser` option behavior in util-linux’s `ts` test framework. It validates environment handling and `--pty` behavior under root-only conditions.

### Important Symbols / Configuration
- `TS_TOPDIR`, `TS_DESC`: test metadata/bootstrap.
- `. "$TS_TOPDIR/functions.sh"` + `ts_init`, `ts_finalize`: framework lifecycle.
- `ts_skip_nonroot`: test requires root privileges.
- `TS_CMD_RUNUSER`, `TS_HELPER_STRERROR`: required test commands checked via `ts_check_test_command`.
- Subtests:
  - `whitelist-environment`
  - `preserve-environment`
  - `pty`
- Helper function:
  - `compare_ptys()`: compares caller TTY vs `runuser --pty` child TTY; sets global `errmsg` on failure.

### Dependencies
- Internal test harness: `functions.sh` and `ts_*` helpers.
- External tools/commands:
  - `runuser` (target under test)
  - `ps` (TTY detection, version check)
  - `sed` (normalizing root home path output)
  - `grep` (ENOTTY detection in error log)
- Shell assumptions: bash features (`[[ ]]`, regex matching, local vars, function syntax).

### Integration Role
- Fits into util-linux runuser test suite as an option-semantics verifier.
- Uses harness output/error channels (`$TS_OUTPUT`, `$TS_ERRLOG`) and subtest boundaries so CI can report granular pass/skip/fail status.
- Handles environment variance by:
  - masking root home path output
  - skipping when login session cannot open TTY (`ENOTTY`)
  - skipping `pty` checks when pseudo-terminal context is unavailable.

### Risks / Edge Cases
- TTY-sensitive behavior can cause skips in non-interactive/CI environments.
- `sed` rewrite (`s|\/.*|<root home dir>|`) is broad; could mask more than intended if output format changes.
- `compare_ptys` assumes `pts/N` naming pattern; nonstandard tty formats may trigger skip/failure.
- Global mutable `errmsg` must be unset carefully (partially handled after skip).

### Study Notes
- The script tests both clearing and selective retention of env vars:
  - `--login` clears by default (`UL_TEST_VAR` expected cleared)
  - `--whitelist-environment UL_TEST_VAR --login` preserves selected var.
- `--preserve-environment` is tested specifically for `HOME`, contrasting default behavior.
- `--pty` validation is structural (different PTY allocated), not full functional PTY interaction testing.

