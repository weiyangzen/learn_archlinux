# Research: sources/base-system/shadow/tests/newusers/61_update_no_shell/newusers.test

Source group: `group-006827-e90c531737f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/61_update_no_shell/config.txt`

### Purpose
Defines the test precondition: user `foo` already exists with password `fooPass`.

### Important symbols / configuration
- Plain-text fixture statement:
  - `User foo exists, with password fooPass`

### Dependencies
- Consumed by the surrounding shadow test harness (not directly executable on its own).

### Integration role
- Supplies initial account-state assumptions for the paired `newusers.test` scenario.

### Risks
- Human-readable fixture text can drift from actual setup logic if harness parsing/semantics change.
- Password value in fixtures may imply deterministic setup; mismatches could invalidate assertions.

### Study notes
- This file is only a declarative precondition; behavior validation happens in `newusers.test` plus referenced expected files.

---

## `sources/base-system/shadow/tests/newusers/61_update_no_shell/newusers.test`

### Purpose
Shell-based integration test verifying `newusers` updates an existing user record (log message says GECOS update) without breaking account databases.

### Important symbols / configuration
- `set -e`: fail fast on first command error.
- `cd $(dirname $0)`: run relative to test directory.
- Sources shared helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle/control:
  - `save_config`
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - `change_config`
  - `restore_config`, `trap '' 0`
- Core action:
  - `newusers data/newusers.list`
- Verification checks via `../../common/compare_file.pl`:
  - `data/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `data/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`

### Dependencies
- External command: `newusers`
- Test harness scripts: `config.sh`, `log.sh`
- Comparator utility: `compare_file.pl`
- Fixture/expected files under `data/` and `config/etc/`

### Integration role
- Part of shadow’s `newusers` regression suite; validates end-to-end mutation and non-mutation of system account files under a specific update scenario (`61_update_no_shell`).

### Risks
- Direct comparison against `/etc/*` requires controlled test environment; unsafe outside isolated harness/container.
- Test intent text (“update gecos”) may diverge from directory name (“update_no_shell”), so interpretation depends on unseen `data/newusers.list`.
- Trap on `0` (EXIT) assumes POSIX shell behavior; generally fine, but subtle shell differences can affect cleanup patterns.

### Study notes
- Key invariant pattern: run `newusers`, then assert full-file equality for passwd/group/shadow/gshadow.
- To fully confirm “no shell update” semantics, inspect `data/newusers.list` and expected `data/passwd` delta (not provided here).

