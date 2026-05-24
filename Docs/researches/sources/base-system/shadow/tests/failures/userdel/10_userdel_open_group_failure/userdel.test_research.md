# Research: sources/base-system/shadow/tests/failures/userdel/10_userdel_open_group_failure/userdel.test

Source group: `group-005560-8374f785c1da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `sources/base-system/shadow/tests/failures/userdel/10_userdel_open_group_failure/config.txt`

- **Purpose**: Defines minimal group fixture data for the failure test scenario.
- **Important symbols/configuration**:
  - `group foo, GID 1000`: test group entry expected to exist before `userdel foo` runs.
- **Dependencies**:
  - Consumed indirectly by the test harness (`save_config` / `change_config`) from shared scripts; exact parser/loader behavior is outside this file.
- **Integration role**:
  - Provides deterministic `/etc/group` baseline so the test can assert no mutation occurs when open of `/etc/group` fails.
- **Risks**:
  - Very sparse fixture; if surrounding harness expects additional group metadata, this file alone may be insufficient without companion defaults.
- **Study notes**:
  - This file is intentionally tiny; most behavior is driven by harness scripts and injected I/O failure, not by rich fixture content.

## `userdel.test` — `sources/base-system/shadow/tests/failures/userdel/10_userdel_open_group_failure/userdel.test`

- **Purpose**: Validates `userdel` failure handling when `/etc/group` cannot be opened for read/write.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - `. ../../../common/config.sh` and `. ../../../common/log.sh`: imports test harness functions.
  - `save_config`, `change_config`, `restore_config`: setup/teardown of system account files.
  - `trap '... restore_config' 0`: guarantees rollback on exit/failure.
  - `LD_PRELOAD=.../open_RDWR_failure.so` with `FAILURE_PATH=/etc/group`: fault injection point.
  - Expected exit status: `10` (`test "$status" = "10"`).
  - Golden stderr check: `diff -au data/userdel.err tmp/userdel.err`.
  - Integrity checks: `compare_file.pl` for `passwd`, `group`, `shadow`, `gshadow`.
- **Dependencies**:
  - Shared harness scripts and utilities in `../../../common/`.
  - Preload library `open_RDWR_failure.so` to force open failure.
  - Expected output fixture `data/userdel.err`.
  - Runtime `userdel` binary and writable test environment for `/etc/*` substitutions via harness.
- **Integration role**:
  - Part of Shadow’s negative/failure-path regression suite for `userdel`.
  - Confirms both user-visible behavior (error message + exit code) and safety property (no partial file changes).
- **Risks**:
  - Exit-code contract (`10`) is strict; upstream behavior changes could break test even if semantics remain acceptable.
  - Stderr text diff is brittle to message wording/localization changes.
  - Relies on `LD_PRELOAD`; may fail in restricted or non-glibc environments.
  - Uses shell idiom `&& exit 1 || { status=$?; }` which is correct here but subtle for maintainers.
- **Study notes**:
  - Core assertion is transactional safety under I/O failure, not just command failure.
  - Good example of combining fault injection + post-state file comparisons to detect silent corruption.

