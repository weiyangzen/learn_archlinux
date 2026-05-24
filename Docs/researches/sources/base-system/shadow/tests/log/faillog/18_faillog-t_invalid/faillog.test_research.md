# Research: sources/base-system/shadow/tests/log/faillog/18_faillog-t_invalid/faillog.test

Source group: `group-006362-d97e706fabe3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/faillog/18_faillog-t_invalid/config.txt`

### Purpose
Defines test preconditions for the `faillog -t bad` invalid-argument case.

### Important symbols / configuration
- `user foo exists, UID 1000`:
  - Declares an expected account fixture used by the test harness.
  - Ensures a known user/UID environment before running the shell test.

### Dependencies
- Consumed by the Shadow test framework (not directly by shell code in this file).
- Depends on a harness parser that can interpret this declarative line.

### Integration role
- Acts as environment metadata paired with `faillog.test`.
- Helps keep test behavior deterministic across runs by pinning user-state assumptions.

### Risks
- If `foo` is missing or has a different UID in the effective test environment, results may be misleading or setup may fail.
- Implicit reliance on harness behavior; format changes could silently break fixture application.

### Study notes
- This file is minimal but important for reproducibility.
- Verify how `common/config.sh` or surrounding harness ingests `config.txt` when tracing setup failures.

---

## `sources/base-system/shadow/tests/log/faillog/18_faillog-t_invalid/faillog.test`

### Purpose
Regression/behavior test verifying `faillog` rejects an invalid `-t` argument (`bad`), returns exit code `3`, and emits the expected usage/error text.

### Important symbols / configuration
- `set -e`: fail fast on unexpected command errors.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: imports shared test utilities.
- `log_start`, `log_status`: standardized test lifecycle logging.
- `save_config` / `restore_config` + `trap ... 0`: protect and restore system config/files on exit/failure.
- `change_config`: applies test-local config context.
- `> /var/log/faillog`: creates/truncates faillog DB file explicitly for test.
- `faillog -t bad 2>tmp/faillog.err && exit 1 || { status=$?; }`:
  - Enforces failure path.
  - Captures nonzero exit code in `status`.
- `test "$status" = "3"`: asserts contract for invalid range input.
- `diff -au data/faillog.err tmp/faillog.err`: asserts exact stderr/usage output.

### Dependencies
- External binary: `faillog`.
- Shell/core tools: `diff`, `cat`, `test`, redirection.
- Writable paths: `/var/log/faillog`, local `tmp/`, expected file `data/faillog.err`.
- Harness functions from shared `common/*.sh`.

### Integration role
- One case in Shadow’s faillog CLI validation suite.
- Confirms both API-level behavior (exit code) and UX contract (message text), guarding against regressions in argument parsing or error handling.

### Risks
- Test mutates real `/var/log/faillog` and explicitly notes it will not be restored; can contaminate host/container state.
- Brittle message matching: exact `diff` can fail on harmless wording/formatting/localization changes.
- Exit-code expectation (`3`) is implementation-specific; upstream semantic change would require coordinated test update.

### Study notes
- Good pattern for negative-path CLI tests: force failure, capture status, assert stderr fixture.
- Review `data/faillog.err` alongside this script to understand the exact expected parser diagnostics.
- If flaky, check permissions and whether tests are run in isolated environment with controlled `/var/log`.

