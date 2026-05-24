# Research: sources/base-system/shadow/tests/newusers/02_update_password/newusers.test

Source group: `group-006602-224fe09633ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/02_update_password/config.txt`

- **Purpose**
  - Declares the test precondition: user `foo` already exists and currently has password `fooPass`.
  - Serves as human-readable scenario context for `02_update_password`.

- **Important symbols/configuration**
  - `foo` (existing account identity).
  - `fooPass` (baseline password before running `newusers` update flow).

- **Dependencies**
  - Indirectly depends on test harness/setup scripts that materialize this stated state in `/etc/passwd` and `/etc/shadow`.
  - No executable logic in this file.

- **Integration role**
  - Documents expected initial state used by `newusers.test` and fixture files (`config/etc/*`, `data/*`).

- **Risks**
  - Drift risk if documented precondition stops matching actual fixture/setup behavior.
  - Plaintext password mention is test-only but could normalize insecure patterns if copied outside tests.

- **Study notes**
  - Treat this as scenario metadata, not an authoritative machine-checked source.
  - Verify alongside fixture files and setup helpers when debugging failures.

## FILE: `sources/base-system/shadow/tests/newusers/02_update_password/newusers.test`

- **Purpose**
  - End-to-end regression test ensuring `newusers` can update password data for an already-existing user without unintended changes to other account databases.

- **Important symbols/configuration**
  - `set -e`: abort on first failing command.
  - `cd $(dirname $0)`: run relative to test directory.
  - Sourced helpers:
    - `../../common/config.sh`
    - `../../common/log.sh`
  - Lifecycle calls:
    - `save_config`, `change_config`, `restore_config`
    - `log_start`, `log_status`
  - Failure trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Core action:
    - `newusers data/newusers.list`
  - Verification checks:
    - `compare_file.pl` compares expected vs live:
      - `config/etc/passwd` vs `/etc/passwd`
      - `config/etc/group` vs `/etc/group`
      - `data/shadow` vs `/etc/shadow`
      - `config/etc/gshadow` vs `/etc/gshadow`
  - Success finalization:
    - logs `SUCCESS`, restores config, clears trap.

- **Dependencies**
  - External binary: `newusers`.
  - Perl helper: `../../common/compare_file.pl`.
  - Test harness shell libs (`config.sh`, `log.sh`).
  - Fixture inputs under `config/` and `data/`.
  - Requires permission to modify/read system account files (or sandboxed test substitutes via harness).

- **Integration role**
  - Part of Shadow’s `newusers` test suite; validates update behavior and file integrity boundaries.
  - Confirms only shadow password content changes as expected while passwd/group/gshadow remain aligned with fixtures.

- **Risks**
  - Environment-coupled: touching `/etc/*` can be dangerous outside isolated test environments.
  - Fragile to formatting/order differences in account files if `compare_file.pl` is strict.
  - Trap on `EXIT` (`0`) helps cleanup, but abrupt process termination could still leave altered state.
  - Assumes `newusers.list` and expected `data/shadow` are consistent; mismatch yields opaque failures.

- **Study notes**
  - Read `data/newusers.list` and `data/shadow` next to understand exact password update semantics.
  - Inspect `config.sh` to confirm whether `/etc/*` are real system files or redirected fixtures in test mode.
  - When failures occur, first identify which of the four compare steps diverged; that localizes regression scope quickly.

