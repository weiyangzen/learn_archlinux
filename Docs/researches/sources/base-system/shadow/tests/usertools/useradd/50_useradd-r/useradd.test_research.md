# Research: sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/useradd.test

Source group: `group-007893-2cb6f43c275e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/config.txt`

- **Purpose**
  - Scenario definition for a `useradd -r` test case: describes initial account/group state and expected special group memberships/admin roles for user `foo`.

- **Important symbols / configuration**
  - Comments document known test credentials:
    - root password: `rootF00barbaz`
    - myuser password: `myuserF00barbaz`
  - Group-state notes for `foo` include split-location edge cases:
    - Present only in `/etc/group` for `users`
    - Present only in `/etc/gshadow` for `tty`
    - Member/admin combinations across `floppy`, `disk`, `fax`, `cdrom`

- **Dependencies**
  - Consumed indirectly by shared test harness helpers (`config.sh` flow in sibling test script).
  - Relies on shadow-utils test environment conventions for synthesizing `/etc/{passwd,group,shadow,gshadow}` state.

- **Integration role**
  - Acts as declarative fixture input for this directory’s test run, shaping the baseline before `useradd -r foo` is executed.

- **Risks**
  - Divergence between comments and actual generated fixture files can produce misleading debugging signals.
  - Split membership between `/etc/group` and `/etc/gshadow` is fragile and can expose parser/normalization differences.

- **Study notes**
  - This file is metadata-like, not executable; validate behavior by tracing how `change_config` interprets it.
  - The unusual “only in one file” entries are likely intentional regression coverage for group database consistency.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/useradd.test`

- **Purpose**
  - End-to-end regression test verifying `useradd -r foo` creates a system user and updates all account databases exactly as expected.

- **Important symbols / configuration**
  - `set -e`: hard-fail on first command error.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle functions:
    - `save_config`, `change_config`, `restore_config`
    - `log_start`, `log_status`
  - Failure trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Verification commands:
    - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

- **Dependencies**
  - External binaries/scripts: `useradd`, `compare_file.pl`, shell.
  - Expected snapshots under local `data/` (`passwd`, `group`, `shadow`, `gshadow`).

- **Integration role**
  - Part of shadow’s `usertools/useradd` test suite; validates system-user semantics (`-r`) plus cross-file consistency after mutation.

- **Risks**
  - Direct comparison to full system files can be sensitive to environment drift (UID/GID ranges, preexisting entries, distro defaults).
  - Trap on EXIT (`0`) is correctly neutralized at end (`trap '' 0`), but early helper failures still depend on robust `restore_config`.
  - Assumes deterministic ordering/formatting in account files.

- **Study notes**
  - Test pattern is “prepare fixture -> mutate -> compare golden files -> cleanup”; reuse this template for adjacent useradd cases.
  - To debug failures, inspect diffs between `data/*` and live `/etc/*` immediately before `restore_config`.

