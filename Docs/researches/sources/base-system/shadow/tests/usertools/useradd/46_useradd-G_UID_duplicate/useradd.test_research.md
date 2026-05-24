# Research: sources/base-system/shadow/tests/usertools/useradd/46_useradd-G_UID_duplicate/useradd.test

Source group: `group-007877-06d26cc68b4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/46_useradd-G_UID_duplicate/config.txt`

**Purpose**
- Describes initial fixture state for the test scenario: pre-seeded user/group relationships (especially split/inconsistent entries across `/etc/group` and `/etc/gshadow`) and known passwords for test accounts.
- Sets up conditions to exercise `useradd -G` behavior when group references may be duplicated or resolved by mixed name/GID input.

**Important symbols / configuration**
- Commented credentials:
  - root: `rootF00barbaz`
  - myuser: `myuserF00barbaz`
- Group membership/admin declarations for `foo`, including asymmetric presence:
  - only in `/etc/group` (e.g., `users`)
  - only in `/etc/gshadow` (e.g., `tty`, and cdrom membership/admin note)
  - both member/admin combinations (`disk`, `fax`, `floppy`).

**Dependencies**
- Consumed indirectly by shared test harness (`save_config`, `change_config`, `restore_config`) sourced in the test script.
- Relies on shadow test framework’s mechanism that materializes these textual fixture instructions into real `/etc/*` test files.

**Integration role**
- Provides baseline state before `useradd.test` runs, ensuring reproducible checks against expected `data/*` outputs.

**Risks / edge concerns**
- Fixture intentionally includes split-brain group state across group databases; if harness parsing changes, this test may fail for setup reasons rather than `useradd` logic.
- Password hints in comments are sensitive in real systems; acceptable in isolated test fixtures but worth containing to test-only contexts.

**Study notes**
- Good example of how shadow tests model legacy/inconsistent NSS-like states to validate tool robustness.
- The “duplicate group via mixed token” angle likely depends on `12` resolving to an existing group (`cdrom`), making duplication prevention observable.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/46_useradd-G_UID_duplicate/useradd.test`

**Purpose**
- Verifies `useradd` adds a new user to supplementary groups only once even when `-G` contains duplicates by name and numeric ID (`bin,adm,12,cdrom,12`).

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle functions:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Safety trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` to restore state on exit/failure.
- Validation:
  - `compare_file.pl` against expected `data/passwd`, `data/group`, `data/shadow`, `data/gshadow`.

**Dependencies**
- External commands/scripts: `useradd`, Perl comparator script, shell harness libraries.
- Expected-result files under local `data/` directory (not shown here) define authoritative outcomes.

**Integration role**
- Part of shadow’s usertools regression suite; ensures deterministic account database mutations and no duplicated group membership entries across both group and gshadow stores.

**Risks / edge concerns**
- Assumes stable mapping of numeric token `12` to a specific group in test fixture; environment drift would invalidate expectation.
- Direct `/etc/*` checks require strict sandbox/test isolation; accidental execution outside harnessed environment is hazardous.
- Trap uses `0` (EXIT) and is correctly cleared at end; any early script edits could leave restoration incomplete.

**Study notes**
- Pattern shows canonical shadow test flow: setup fixture, run single operation, compare full account DB snapshots.
- Full-file snapshot assertions are strong for regression detection but can be brittle when unrelated formatting/order changes occur.

