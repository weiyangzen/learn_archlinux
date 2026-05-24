# Research: sources/base-system/shadow/tests/usertools/useradd/59_useradd-e-1-f-1/useradd.test

Source group: `group-007929-c848624ed112`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/59_useradd-e-1-f-1/config.txt`

- **Purpose**
  - Defines the fixture state and expected group topology used by this specific `useradd` test scenario.
  - Documents intended pre-test account/group relationships for user `foo` across `/etc/group` and `/etc/gshadow`.

- **Important symbols / configuration**
  - Human-readable fixture notes (not executable config syntax):
  - `user foo` appears in:
    - `users` (only in `/etc/group`)
    - `tty` (only in `/etc/gshadow`)
    - `floppy`
    - admin of `disk`
    - admin+member of `fax`
    - admin+member of `cdrom` (only in `/etc/gshadow`)
  - Password comments indicate known fixture credentials for `root` and `myuser`.

- **Dependencies**
  - Consumed indirectly by the shadow test harness conventions for this case directory.
  - Semantically tied to expected `data/{group,gshadow,...}` snapshots used by comparator scripts.

- **Integration role**
  - Serves as test-case metadata so maintainers can understand why expected NSS/account files contain asymmetries between `group` and `gshadow`.
  - Supports reproducibility/debugging when `useradd` output differs from expected files.

- **Risks**
  - Because this is free-form text, drift between comments and actual `data/*` expected files can mislead debugging.
  - Asymmetric group/gshadow membership expectations are subtle and easy to misinterpret as corruption rather than intentional fixture design.

- **Study notes**
  - Treat this file as intent documentation; authoritative pass/fail data comes from `data/*` compared in the test script.
  - Pay attention to split authority between `/etc/group` vs `/etc/gshadow` when analyzing failures.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/59_useradd-e-1-f-1/useradd.test`

- **Purpose**
  - Verifies `useradd` accepts `-e -1` (no account expiry) and `-f -1` (no inactivity lock) for new user creation.

- **Important symbols / configuration**
  - `set -e`: immediate abort on command failure.
  - `log_start`, `log_status`: lifecycle logging hooks from common test utilities.
  - `save_config` / `change_config` / `restore_config`: fixture sandboxing of account database files.
  - `trap '... restore_config' 0`: ensures cleanup and failure status on premature exit.
  - Core command under test: `useradd -e -1 -f -1 foo`.
  - Validation commands:
    - `compare_file.pl data/passwd /etc/passwd`
    - `compare_file.pl data/group /etc/group`
    - `compare_file.pl data/shadow /etc/shadow`
    - `compare_file.pl data/gshadow /etc/gshadow`

- **Dependencies**
  - Shell runtime (`/bin/sh`), `useradd` binary.
  - Shared harness scripts:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
    - `../../../common/compare_file.pl`
  - Expected snapshots in local `data/` directory.

- **Integration role**
  - Part of shadow’s usertools regression suite; guards semantics of special `-1` values for expiry/inactivity fields.
  - Confirms not only command success but full-system file side effects across passwd/group/shadow/gshadow.

- **Risks**
  - High coupling to exact textual formatting/content of system files; benign upstream formatting changes can cause test failures.
  - Requires privileged/system-like test environment where account DB files are writable via harness redirection/mocking.
  - If cleanup trap logic is bypassed externally, fixture contamination can cascade into neighboring tests.

- **Study notes**
  - This is a golden-file test: behavior is defined by complete file snapshots, not just exit codes.
  - Investigate failures by diffing each target file independently; `shadow`/`gshadow` failures often reveal option parsing vs policy-default issues.

