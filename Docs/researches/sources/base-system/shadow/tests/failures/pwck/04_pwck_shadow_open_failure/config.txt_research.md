# Research: sources/base-system/shadow/tests/failures/pwck/04_pwck_shadow_open_failure/config.txt

Source group: `group-005417-3a25df2aa6c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/pwck/04_pwck_shadow_open_failure/config.txt`

### Purpose
Defines minimal account database input for this failure test case. It provides group metadata used when test fixtures are installed into `/etc/*` via shared test helpers.

### Important symbols / configuration
- `group foo, GID 1000`
  - Declares one group entry (`foo`) with GID `1000`.
  - Likely consumed by the shared `change_config` flow to generate `config/etc/group` and related files.

### Dependencies
- Indirectly depends on the common test harness that parses this config format (`../../../common/config.sh`-driven workflow from the test script).

### Integration role
- Acts as fixture source material for the scenario where `pwck` is executed and shadow-file open is forced to fail.
- Keeps fixture scope minimal so failure behavior is isolated to file-open error handling, not data complexity.

### Risks
- Very sparse fixture content may miss edge behavior tied to multiple groups/users.
- Custom config format is nonstandard; parser expectations in common scripts are a coupling point.

### Study notes
- Verify how this line is transformed into `config/etc/*` files by common helpers when tracing fixture generation bugs.


## `sources/base-system/shadow/tests/failures/pwck/04_pwck_shadow_open_failure/pwck.test`

### Purpose
Negative test ensuring `pwck` reports an error and returns the expected exit code when the local shadow file cannot be opened.

### Important symbols / configuration
- `set -e`: aborts on unhandled command failures.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: default failure/cleanup path on script exit.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared fixture/logging utilities.
- `save_config`, `change_config`, `restore_config`: snapshot/replace/restore system account files.
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=data/shadow`
  - Forces open with RDWR on `data/shadow` to fail for `pwck`.
- Status capture pattern:
  - `pwck ... && exit 1 || { status=$?; }`
  - Treats success as test failure; captures nonzero exit status.
- Assertions:
  - `test "$status" = "3"` expected exit code.
  - `diff -au data/pwck.err tmp/pwck.err` validates exact stderr text.
  - `compare_file.pl ...` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.

### Dependencies
- Runtime tools: `pwck`, `diff`, shell utilities.
- Test infra: `open_RDWR_failure.so`, `compare_file.pl`, common `config.sh`/`log.sh`.
- File layout assumptions: `data/passwd`, `data/shadow`, `data/pwck.err`, `tmp/`.

### Integration role
- Part of `shadow` project failure-suite coverage for `pwck`.
- Validates both behavior and non-destructive guarantees under I/O error paths.
- Contributes regression protection for error messaging and exit-code contract.

### Risks
- Assertion on exact stderr text is brittle across localization/message wording changes.
- `set -e` plus compound `&&/||` logic is subtle; future edits can accidentally change control flow.
- Test appears to operate on `/etc/*` via fixture swapping; risky if isolation/sandboxing is not enforced by harness.

### Study notes
- Confirm why expected exit status is specifically `3` in `pwck` conventions.
- Check whether stderr matching should be normalized for locale to reduce false failures.
- Review `open_RDWR_failure.so` semantics to ensure the injected failure condition matches the intended open mode/path.

