# Research: sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members/userdel.test

Source group: `group-007326-3ce6a39e5aef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members/config.txt`

**Purpose**
Defines the initial account/group state for this test case: user `foo` exists and is listed in group `users` via `/etc/group` membership entries.

**Important symbols/configuration**
- `user foo`
- Membership location constraint: “according to `/etc/group` only” (implies group member-list handling is the behavior under test, not primary GID resolution from passwd alone).

**Dependencies**
- Consumed by shared test harness logic (`change_config` from common scripts) to materialize fixture files before running `userdel`.

**Integration role**
- Provides the minimal fixture needed to verify `userdel` cleans stale member-list entries in `/etc/group` (and likely corresponding gshadow metadata expectations).

**Risks**
- Ambiguity if fixture generation differs across environments (e.g., default groups, NSS behavior); this file is declarative and depends heavily on common harness correctness.

**Study notes**
- This line is the scenario contract; expected outputs are enforced later by golden files under `data/` via file comparisons.

---

## `sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members/userdel.test`

**Purpose**
End-to-end regression test asserting `userdel foo` removes user `foo` from group membership lists while preserving expected account DB state.

**Important symbols/configuration**
- `set -e`: fail fast on any command error.
- `log_start`, `log_status`: structured test logging.
- `save_config` / `restore_config` / `change_config`: harness lifecycle for backing up, applying, and restoring system account files.
- `trap '...; restore_config' 0`: guarantees cleanup/reporting on exit (success or failure) until disabled at end.
- Core action: `userdel foo`.
- Verification: `../../common/compare_file.pl` against:
  - `data/passwd` vs `/etc/passwd`
  - `data/group` vs `/etc/group`
  - `data/shadow` vs `/etc/shadow`
  - `data/gshadow` vs `/etc/gshadow`

**Dependencies**
- Shell runtime (`/bin/sh`).
- Common harness scripts:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Comparator tool: `../../common/compare_file.pl`
- Golden expected outputs in local `data/` directory.
- System `userdel` binary and writable test environment for passwd/group/shadow files.

**Integration role**
- Sits in shadow’s `tests/usertools` suite as a targeted behavior check for `userdel` side effects on group member lists and related account DB files.
- Validates both direct target (`/etc/group`) and collateral consistency (`passwd`, `shadow`, `gshadow`).

**Risks**
- Message typo: `Create user test1 (useradd test1)...` does not match action `userdel foo`; can confuse diagnostics.
- Test is strict whole-file compare; unrelated formatting/order differences in generated files could cause failures.
- Relies on harness isolation; accidental use of real system files would be high risk (mitigated by expected test framework setup).

**Study notes**
- Cleanup discipline is strong: trap-based restore plus explicit success restore and trap reset.
- The intent is broader than a single file check: it enforces canonical post-deletion state across all core account databases.

