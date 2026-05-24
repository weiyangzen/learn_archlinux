# Research: sources/base-system/util-linux/tests/ts/waitpid/pidfd-ino

Source group: `group-009508-08a4b6b6a9bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/ts/waitpid/pidfd-ino`

**Purpose**
- Test `waitpid` support for pidfd-inode style identifiers (via `getino`) plus mixed argument formats and count-limited waits.
- Validate behavior across kernels where pidfs/pidfd inode support may not exist.

**Important symbols / configuration**
- `TS_TOPDIR`, `TS_DESC="pidfd-ino"`: standard test metadata.
- Sourced harness: `. "$TS_TOPDIR/functions.sh"`.
- `ts_kernel_ver_lt 6 9` sets `TS_KNOWN_FAIL="yes"` for older kernels.
- Command prerequisites:
  - `ts_check_test_command "$TS_CMD_WAITPID"`
  - `ts_check_test_command "$TS_CMD_GETINO"`
- Subtests:
  - `one-pid-arg`: wait on one inode-derived pid token.
  - `mixed-pid-formats`: wait on one inode token + one raw PID.
  - `count`: `-c 1` with mixed literal `1` + inode-derived target.
- Output channels:
  - Normal output to `"$TS_OUTPUT"`.
  - Errors + captured exit codes to `"$TS_ERRLOG"`.

**Dependencies**
- util-linux test harness functions (`ts_init`, `ts_init_subtest`, `ts_finalize_subtest`, `ts_finalize`).
- Test binaries configured as `TS_CMD_WAITPID` and `TS_CMD_GETINO`.
- Kernel behavior (>= 6.9 expected for pidfd inode path).

**Integration role**
- Extends `waitpid` test coverage beyond plain numeric PIDs by exercising pidfd/inode identity handling.
- Explicitly encodes kernel-version-conditioned expectations (`TS_KNOWN_FAIL`) to keep CI signal meaningful on older systems.

**Risks / edge cases**
- Timing-sensitive background jobs (`sleep 0.2/0.5/0.6`) can be flaky under heavy load.
- Version gate assumes kernel version check is sufficient proxy for runtime feature availability.
- Comment references “pidfs” wording; if terminology/feature mapping changes, future maintainers may misread intent.

**Study notes**
- Compare expected output patterns in `.exp` files (not shown) to understand pass/fail criteria.
- Confirm how `TS_CMD_GETINO -p <pid>` encodes identifiers and how `waitpid` parser distinguishes inode tokens vs numeric PIDs.
- Check harness semantics for `TS_KNOWN_FAIL` in reporting pipelines.

---

### FILE: `sources/base-system/util-linux/tests/ts/waitpid/waitpid`

**Purpose**
- Baseline functional test suite for `waitpid` command behavior: normal waiting, timeout handling, exited-process query, and count-limited waiting.

**Important symbols / configuration**
- `TS_DESC="waitpid"` with standard harness setup via `functions.sh`.
- Required command check: `ts_check_test_command "$TS_CMD_WAITPID"`.
- Subtests:
  - `normal`: spawns two background jobs, writes markers (`3`, then wait, then `4`) to verify ordering/blocking.
  - `timeout`: `--verbose --timeout 0.1 1`, captures stdout/stderr and exit code.
  - `exited`: `--verbose --exited 2147483647`, captures exit code to error log.
  - `count`: `--count 1 1 "$BG1"` with one sleeping background process.
- Compatibility handling: `ts_skip_exitcode_not_supported` after first wait invocation.

**Dependencies**
- util-linux test harness shell functions and environment variables.
- `TS_CMD_WAITPID` binary under test.
- Shell job control + timing via `sleep`.

**Integration role**
- Core coverage for `waitpid` CLI semantics and return-code behavior.
- Acts as foundational test file that `pidfd-ino` complements for newer identifier forms.

**Risks / edge cases**
- Uses short sleeps and fixed timeout (`0.1`), potentially brittle on slow/loaded test hosts.
- Magic values (`1`, `2147483647`) rely on `waitpid` argument semantics that are not documented inline.
- Exit-code handling may differ across platforms; `ts_skip_exitcode_not_supported` mitigates but may hide subtle regressions.

**Study notes**
- Trace expected stderr/stdout separation to understand which diagnostics are contractually stable.
- Inspect command implementation for `--exited`, `--count`, and timeout return codes to map each subtest’s assertion intent.
- Review CI environments for timing jitter if intermittent failures appear.

