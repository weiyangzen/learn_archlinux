# Research: sources/base-system/shadow/tests/usertools/08_userdel_del_from_group_and_gshadow/userdel.test

Source group: `group-007338-bec5eecc6832`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/08_userdel_del_from_group_and_gshadow/config.txt`

### Purpose
Defines the pre-test account/group state that the test harness should materialize before running `userdel.test`.

### Important symbols / configuration
- `user foo, in group users and mail according to /etc/group`
- `user foo, in group disk and audio according to /etc/gshadow`
- `foo member and admin of group users according to /etc/gshadow`
- `root in group users`

These lines describe intentionally mixed membership/admin entries across `group` and `gshadow`, likely to verify cleanup in both files after deleting `foo`.

### Dependencies
- Consumed by shared test setup logic (`change_config` from `../../common/config.sh`), not directly by shell code in this file.
- Semantics depend on the parser in the common test framework.

### Integration role
Acts as declarative fixture input for this specific userdel regression case (`08_userdel_del_from_group_and_gshadow`).

### Risks
- If config parser behavior changes, these natural-language-like lines may be interpreted differently.
- Divergent `group` vs `gshadow` memberships are deliberate here; if setup fails, test may produce misleading pass/fail outcomes.

### Study notes
- This fixture is focused on membership/admin-list cleanup, not only account deletion.
- Presence of `root in group users` suggests expected selective removal: only `foo` should be pruned.

---

## FILE: `sources/base-system/shadow/tests/usertools/08_userdel_del_from_group_and_gshadow/userdel.test`

### Purpose
End-to-end test verifying that `userdel foo` removes user `foo` from account databases and from membership/admin lists in both `/etc/group` and `/etc/gshadow`.

### Important symbols / configuration
- `set -e`: fail fast on command error.
- `log_start`, `log_status`: structured test logging from common helpers.
- `save_config` / `restore_config`: snapshot and rollback of system account files.
- `trap '... restore_config' 0`: guarantees restoration on script exit (success or failure) until trap is cleared.
- `change_config`: applies fixture state (from local `config.txt` via common framework).
- Validation calls:
  - `compare_file.pl data/passwd /etc/passwd`
  - `compare_file.pl data/group /etc/group`
  - `compare_file.pl data/shadow /etc/shadow`
  - `compare_file.pl data/gshadow /etc/gshadow`

### Dependencies
- `../../common/config.sh`
- `../../common/log.sh`
- `../../common/compare_file.pl`
- Expected-output fixtures under local `data/` directory.
- System utility under test: `userdel`.

### Integration role
Part of shadow’s `usertools` test suite; this case targets cross-file consistency of deletion effects, especially group/gshadow list maintenance.

### Risks
- Test mutates real `/etc/*` files in its environment; relies heavily on robust save/restore.
- Coverage is state-based (file diff) and may miss transient side effects not represented in expected files.
- `set -e` can mask intermediate diagnostics unless logs are sufficient.

### Study notes
- The trap strategy plus explicit final `restore_config` and `trap '' 0` indicates careful cleanup discipline.
- Checking all four files (`passwd`, `group`, `shadow`, `gshadow`) confirms deletion correctness beyond group-list pruning.

