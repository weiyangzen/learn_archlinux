# Research: sources/base-system/shadow/tests/usertools/51_userdel_delete_users_group_no_gshadow_file/userdel.test

Source group: `group-007510-294301c37757`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/51_userdel_delete_users_group_no_gshadow_file/config.txt`

### Purpose
Defines the test fixture scenario: user `foo` is a member of group `users` as represented in `/etc/group`, with no mention of `/etc/gshadow` data.

### Important symbols / configuration
- `user foo, in group users according to /etc/group only`
  - Establishes the edge case: group membership should still be handled correctly even when gshadow-side data is absent.

### Dependencies
- Consumed by the surrounding shadow test harness (via shared config tooling in sibling scripts).
- Relies on the test framework’s ability to materialize this textual scenario into system account files before execution.

### Integration role
- Provides the precondition for `userdel.test`: deleting `foo` should also clean up the user’s group entry despite missing `/etc/gshadow`.

### Risks
- Ambiguity in this file alone: it does not encode full account/group records, so correctness depends on external fixture generation logic.
- If harness parsing changes, this scenario description could drift from actual prepared state.

### Study notes
- This is a declarative scenario file, not executable logic.
- Key learning focus is the intended state relationship (`/etc/group` authoritative; `/etc/gshadow` absent).

---

## `sources/base-system/shadow/tests/usertools/51_userdel_delete_users_group_no_gshadow_file/userdel.test`

### Purpose
Executable regression test ensuring `userdel foo` succeeds and performs expected account/group cleanup when `/etc/gshadow` is missing.

### Important symbols / configuration
- `set -e`: fail fast on any command error.
- `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared test harness helpers.
- `save_config` / `restore_config`: snapshot and revert system account files.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on abnormal exit.
- `rm -f /etc/gshadow`: forces the missing-gshadow condition.
- `userdel foo`: operation under test.
- `../../common/compare_file.pl data/{passwd,group,shadow} /etc/{passwd,group,shadow}`: validates exact post-state.
- `test ! -f /etc/gshadow`: verifies gshadow remains absent.

### Dependencies
- Shell runtime and root-level ability to mutate `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- Shared harness scripts: `../../common/config.sh`, `../../common/log.sh`, and Perl comparator `../../common/compare_file.pl`.
- Expected golden files under `data/`.

### Integration role
- Part of `shadow` usertools test suite; specifically guards behavior of `userdel` in degraded metadata environments (missing gshadow).
- Protects against regressions where deletion might fail or leave stale group/user entries when only `/etc/group` exists.

### Risks
- Highly environment-sensitive: accidental execution outside isolated test env can damage host account files.
- Assumes deterministic account-file ordering/format matching golden files.
- Trap on `EXIT` (`0`) is robust for cleanup, but any harness bug in `restore_config` is high impact due to `/etc` writes.

### Study notes
- This is a strong negative-path test: intentionally removes a normally present file to validate fallback behavior.
- The success criterion is state-based, not just command exit status.
- Useful pattern: establish fault condition first, perform operation, verify all related account databases.

