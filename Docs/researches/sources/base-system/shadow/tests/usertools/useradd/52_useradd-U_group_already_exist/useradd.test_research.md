# Research: sources/base-system/shadow/tests/usertools/useradd/52_useradd-U_group_already_exist/useradd.test

Source group: `group-007901-1421d8e35c7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — `52_useradd-U_group_already_exist`
**Purpose**
- Defines the fixture state for a negative `useradd -U` case where group name collisions and mixed membership/admin records already exist.

**Important symbols/configuration**
- Scenario centers on `foo` appearing across group databases with intentionally uneven placement:
  - In `users` only via `/etc/group`
  - In `tty` only via `/etc/gshadow`
  - Member/admin combinations in `floppy`, `disk`, `fax`, `cdrom`
- Comments document known test passwords (testsuite/root/myuser), indicating shared harness conventions.

**Dependencies**
- Consumed by test harness-generated config files under `config/etc/*` (used later for file equality checks).

**Integration role**
- Supplies preconditions so `useradd -U foo` should fail specifically because the same-name group already exists, while ensuring no account DB mutation.

**Risks**
- Fixture includes asymmetric `/etc/group` vs `/etc/gshadow` membership; if setup tooling normalizes these, expected behavior may shift.
- Password comments may become stale if harness defaults change.

**Study notes**
- Useful for understanding shadow test philosophy: preserve exact DB state on expected failure paths, even with slightly irregular but valid admin/member topology.

---

## `useradd.test` — `52_useradd-U_group_already_exist`
**Purpose**
- Verifies `useradd -U foo` fails when group `foo` already exists, with correct exit code, exact stderr output, and no filesystem account DB changes.

**Important symbols/configuration**
- `set -e` plus explicit failure handling around `useradd -U foo`.
- Loads shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap '...FAILURE...restore_config' 0` for cleanup on early exit
- Assertions:
  - Exit status must be `9`
  - `tmp/usage.out` must match `data/usage.out` via `diff -au`
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match `config/etc/*` via `compare_file.pl`

**Dependencies**
- Shared shell infrastructure (`config.sh`, `log.sh`)
- Perl comparator `../../../common/compare_file.pl`
- Golden output file `data/usage.out`
- Writable temp path `tmp/usage.out`

**Integration role**
- Regression guard for `useradd` error-path semantics: correct diagnostic + immutable system account files on conflict.

**Risks**
- Message diff is brittle to wording/localization/version changes in `useradd`.
- Hardcoded exit code `9` may vary across implementations/patch levels.
- Test assumes deterministic stderr formatting and no extra warnings.

**Study notes**
- Strong example of failure-path testing: assert both API-level signal (exit code/output) and side-effect absence (DB file identity).

