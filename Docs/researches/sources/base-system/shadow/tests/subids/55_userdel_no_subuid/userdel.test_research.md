# Research: sources/base-system/shadow/tests/subids/55_userdel_no_subuid/userdel.test

Source group: `group-007194-7e56407a7322`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/55_userdel_no_subuid/config.txt`

### Purpose
Defines the initial account/group fixture for this test case, focused on complex group and gshadow relationships for user `foo`.

### Important symbols / configuration
- `user foo` appears across multiple group-admin/member states:
  - Member in `users` only via `/etc/group`
  - Member in `tty` only via `/etc/gshadow`
  - Member in `floppy`
  - Admin of `disk`
  - Admin + member of `fax`
  - Admin + member of `cdrom` only via `/etc/gshadow`
- This intentionally mixes `/etc/group` and `/etc/gshadow` presence to validate cleanup consistency.

### Dependencies
- Consumed by the shared test harness (`change_config` from `../../common/config.sh`) to materialize passwd/group/shadow/gshadow/subid state before running `userdel.test`.

### Integration role
- Acts as the scenario seed for `userdel` behavior under missing `/etc/subuid`.
- Ensures user/group metadata spans both group databases so deletion must scrub all references.

### Risks
- Fixture wording implies expected source-of-truth asymmetries; if harness parsing changes, test semantics could drift.
- “only in /etc/gshadow” entries are easy to mishandle in implementations that primarily parse `/etc/group`.

### Study notes
- Good edge-case matrix for membership/admin cleanup logic.
- Useful to compare with expected `data/group` and `data/gshadow` outputs to see exact post-delete normalization.

---

## FILE: `sources/base-system/shadow/tests/subids/55_userdel_no_subuid/userdel.test`

### Purpose
Regression test: `userdel foo` must succeed and fully clean account/group state even when `/etc/subuid` is absent.

### Important symbols / configuration
- `set -e`: fail-fast behavior for command errors.
- `save_config`, `change_config`, `restore_config`: test environment lifecycle from shared helpers.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: guarantees restoration and failure status on early exit.
- Core action:
  - `rm -f /etc/subuid`
  - `userdel foo`
- Verifications:
  - Compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid` against expected `data/*`.
  - Assert `/etc/subuid` does not exist (`test ! -f /etc/subuid`).

### Dependencies
- `../../common/config.sh`
- `../../common/log.sh`
- `../../common/compare_file.pl`
- System tools: `rm`, `userdel`, `test`.

### Integration role
- Part of `shadow/tests/subids` suite validating subordinate ID handling and robustness of user deletion paths.
- Specifically guards against hard dependency on `/etc/subuid` during deletion/account cleanup.

### Risks
- Message typo: prints `Remove /etc/subgid...` but deletes `/etc/subuid`; can confuse debugging/log review.
- Relies on exact formatting/content matching in expected files; harmless formatting changes could fail test.
- `trap ... 0` style is shell-dependent but generally valid in POSIX `sh` environments used by this suite.

### Study notes
- Key behavioral contract: missing `/etc/subuid` must not block `userdel`.
- Validation scope is strong: checks both account DBs and group admin/member cleanup side effects, not just command exit code.

