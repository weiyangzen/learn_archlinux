# Research: sources/base-system/shadow/tests/failures/pwunconv/02_pwunconv_open_passwd_failure/pwunconv.test

Source group: `group-005453-0b296d4490ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/pwunconv/02_pwunconv_open_passwd_failure/config.txt`

- **Purpose**: Minimal fixture input for this failure test case; defines one group entry (`foo`, GID `1000`).
- **Important symbols/configuration**: Plain-text record `group foo, GID 1000`; no executable logic.
- **Dependencies**: Consumed by the surrounding shadow test harness (exact parser not shown in provided files).
- **Integration role**: Supports environment setup used by `pwunconv.test`, likely helping generate/verify expected `/etc/group` state.
- **Risks**: Very sparse fixture can miss edge cases; correctness depends on external harness interpretation of this format.
- **Study notes**: To understand semantics fully, inspect the shared config loader in `tests/common` (not provided here).

## FILE: `sources/base-system/shadow/tests/failures/pwunconv/02_pwunconv_open_passwd_failure/pwunconv.test`

- **Purpose**: Negative test ensuring `pwunconv` reports failure and exits with status `1` when `/etc/passwd` cannot be opened.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - Sources shared helpers: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Failure injection: `LD_PRELOAD=../../../common/open_RDWR_failure.so` with `FAILURE_PATH=/etc/passwd`.
  - Expected exit status: `test "$status" = "1"`.
  - Error-output oracle: `diff -au data/pwunconv.err tmp/pwunconv.err`.
  - Postcondition checks: `compare_file.pl` verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.
- **Dependencies**:
  - Shared shell utilities and logging/config framework under `tests/common`.
  - Preload shim `open_RDWR_failure.so`.
  - Golden stderr file `data/pwunconv.err`.
  - Perl comparator `../../../common/compare_file.pl`.
  - System command under test: `pwunconv`.
- **Integration role**: Part of the `failures/pwunconv` suite; validates robust error handling plus no partial state mutation on I/O failure.
- **Risks**:
  - Exact stderr diff is brittle across wording/locale/version changes.
  - `LD_PRELOAD` behavior can vary by platform/toolchain/security settings.
  - Relies on trap-based cleanup; abrupt termination outside normal shell flow could leave temp/system state.
- **Study notes**:
  - The `&& exit 1 || { status=$?; }` pattern intentionally captures nonzero exit while still failing if command unexpectedly succeeds.
  - This test checks both control-flow correctness (exit code, message) and data integrity (all account files unchanged), which is key for passwd/shadow tooling safety.

