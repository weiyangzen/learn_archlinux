# Research: sources/base-system/shadow/tests/grouptools/groupadd/07_groupadd_-f_add_existing_GID/groupadd.test

Source group: `group-006034-afb6197f3d2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/07_groupadd_-f_add_existing_GID/config.txt`
### Purpose
Defines the fixture assumptions for this specific `groupadd` test scenario.

### Important symbols / configuration
- Commented credentials:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- State note: `user foo, in group users`
- No executable logic; this is human-readable test context.

### Dependencies
- Consumed indirectly by the surrounding Shadow test harness and setup scripts.
- Relies on external fixture material under `config/` and `data/` used by the test script.

### Integration role
- Documents the expected baseline identity/group environment before running `groupadd -g 1003 -f bar`.
- Helps explain why post-run file comparisons are meaningful.

### Risks
- Fixture notes can drift from actual generated test state if not kept in sync with setup scripts.
- Password hints are sensitive-style metadata (even if test-only), so accidental reuse outside test environments is risky.

### Study notes
- Verify whether `foo` already maps to UID/GID `1003` in actual fixture files (`config/etc/passwd`) to confirm the exact collision source being tested.


## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/07_groupadd_-f_add_existing_GID/groupadd.test`
### Purpose
Regression/behavior test ensuring `groupadd -f` does not fail when requested GID is already in use, and instead creates the group with another GID.

### Important symbols / configuration
- `set -e`: fail fast on command errors.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle helpers:
  - `save_config`
  - `change_config`
  - `restore_config`
- Safety trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core operation:
  - `groupadd -g 1003 -f bar`
- Assertions via file diff:
  - `compare_file.pl config/etc/passwd /etc/passwd`
  - `compare_file.pl data/group /etc/group`
  - `compare_file.pl config/etc/shadow /etc/shadow`
  - `compare_file.pl data/gshadow /etc/gshadow`

### Dependencies
- Shadow test framework common scripts and Perl comparator.
- System account database files under `/etc/*` (test environment must isolate/mount these safely).
- `groupadd` binary behavior from Shadow’s grouptools.

### Integration role
- One targeted case in `grouptools/groupadd` suite validating `-f` semantics under GID conflict conditions.
- Uses golden files (`data/group`, `data/gshadow`) for deterministic expected output.

### Risks
- Hardcoded GID `1003` can become non-conflicting if fixture setup changes.
- Direct comparison against `/etc/*` is environment-sensitive; unsafe or flaky outside controlled test containers/chroots.
- Trap on `0` (EXIT) is robust, but any harness mismatch in `save_config/restore_config` can leak state across tests.

### Study notes
- Check `data/group` and `data/gshadow` to confirm the exact fallback GID chosen for `bar`.
- Review `common/config.sh` to understand how `/etc` is redirected/snapshotted.
- Cross-check neighboring `groupadd` tests for other `-f` edge cases (name conflict, non-numeric GID handling, range constraints).

