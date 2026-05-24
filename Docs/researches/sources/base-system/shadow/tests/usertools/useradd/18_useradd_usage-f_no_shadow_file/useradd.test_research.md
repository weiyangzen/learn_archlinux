# Research: sources/base-system/shadow/tests/usertools/useradd/18_useradd_usage-f_no_shadow_file/useradd.test

Source group: `group-007765-fe65f28e3249`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt` (`.../18_useradd_usage-f_no_shadow_file/config.txt`)
- **Purpose**: Human-readable fixture notes describing expected account/group state for this test scenario, especially edge cases where membership/admin entries exist only in `group` vs `gshadow`.
- **Important symbols/config**:
  - Password comments for `root` and `myuser` indicate known test credentials context.
  - User/group statements define `foo` relationships:
    - member in `users` only via `/etc/group`
    - member in `tty` only via `/etc/gshadow`
    - member in `floppy`
    - admin of `disk`
    - admin+member of `fax`
    - admin+member of `cdrom` only via `/etc/gshadow`
- **Dependencies**: Consumed indirectly by test setup assets under `config/etc/*`; relies on shadow test harness conventions for synthetic `/etc` data.
- **Integration role**: Documents the intended mixed-consistency group database state used to verify `useradd` behavior when `/etc/shadow` is missing.
- **Risks**:
  - Drift risk if actual fixture files (`config/etc/group`, `config/etc/gshadow`) change but this note file is not updated.
  - Ambiguity risk because this file is descriptive, not executable; assertions are elsewhere.
- **Study notes**:
  - Useful for understanding why group/gshadow comparisons are strict in the test.
  - Highlights that the suite intentionally tests non-ideal but realistic NSS file inconsistencies.

### `useradd.test` (`.../18_useradd_usage-f_no_shadow_file/useradd.test`)
- **Purpose**: Regression test ensuring `useradd -f 12 nobody` fails with usage error (exit code `2`) when `/etc/shadow` is absent, and does not mutate account databases.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - Harness imports: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle functions: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Cleanup trap: on any exit, mark failure and restore config; explicitly cleared on success.
  - Core assertions:
    - remove `/etc/shadow`
    - run `useradd -f '12' nobody`, expect non-zero; capture `status`
    - require `status == 2`
    - compare stderr to golden output `data/usage.out`
    - verify `/etc/passwd`, `/etc/group`, `/etc/gshadow` unchanged
    - verify `/etc/shadow` still absent
- **Dependencies**:
  - External binary: `useradd`.
  - Test helper: `compare_file.pl`.
  - Fixture/golden files: `config/etc/passwd`, `config/etc/group`, `config/etc/gshadow`, `data/usage.out`.
  - Writable local temp path: `tmp/usage.out`.
- **Integration role**: Negative-path CLI contract test inside shadow’s `usertools/useradd` suite; validates argument handling + filesystem precondition behavior and side-effect safety.
- **Risks**:
  - Brittle stderr diff: message wording/localization changes can fail test despite correct semantics.
  - Exit-code coupling: assumes `2` remains canonical for this failure mode.
  - Environment sensitivity if harness does not fully isolate `/etc` operations.
- **Study notes**:
  - This is a “no mutation on failure” test as much as a usage/error test.
  - The explicit `/etc/shadow` deletion checks legacy/non-shadow edge handling and guards against partial user creation.

