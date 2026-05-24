# Research: sources/base-system/shadow/tests/usertools/45_usermod-l_existing_username_passwd/usermod.test

Source group: `group-007486-024ebed3309f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/45_usermod-l_existing_username_passwd/config.txt`

### Purpose
Defines the test precondition state: two existing users where the target rename collides (`foo` -> `foo2`).

### Important symbols/configuration
- `user foo exists, UID 1000`
- `user foo2 exists, UID 1001`
- Encodes that `foo2` is already present before `usermod -l foo2 foo`.

### Dependencies
- Consumed indirectly by the test harness/config mutation flow (`save_config`/`change_config`), not directly executable.

### Integration role
- Provides fixture intent for `/etc/passwd` population in this scenario-specific test directory.
- Supports negative-path validation for `usermod` rename collision handling.

### Risks
- If fixture application logic (`change_config`) diverges from this text contract, test meaning can drift.
- UID values are implicit assumptions; if harness normalizes differently, expectations may be misleading.

### Study notes
- This file is declarative and minimal; behavior depends on shared harness scripts not shown here.

---

## FILE: `sources/base-system/shadow/tests/usertools/45_usermod-l_existing_username_passwd/usermod.test`

### Purpose
Validates that renaming a user to an already-existing username fails correctly and does not mutate account databases.

### Important symbols/configuration
- `set -e`: fail-fast shell behavior.
- Harness imports:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup on exit/failure.
- Core command under test:
  - `usermod -l foo2 foo 2>tmp/usermod.err`
- Expected result checks:
  - Exit status must be `9` (`test "$status" = "9"`).
  - Error output must match fixture (`diff -au data/usermod.err tmp/usermod.err`).
  - No changes to `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` via `compare_file.pl`.

### Dependencies
- System binary: `usermod`.
- Shared test utilities: `config.sh`, `log.sh`, `compare_file.pl`.
- Fixtures/artifacts: `config/etc/*`, `data/usermod.err`, `tmp/usermod.err`.
- Environment with writable test temp/config state and access to account files.

### Integration role
- Negative regression test in shadow’s `usertools` suite for username-collision semantics.
- Enforces both API contract (exit code/message) and data integrity (no partial writes).

### Risks
- Hardcoded status `9` may be implementation/version-specific.
- Exact stderr diff is locale/message-text sensitive.
- Direct comparison against live `/etc/*` requires strict harness isolation; otherwise host contamination can cause flakes.

### Study notes
- The script explicitly inverts success (`&& exit 1 || { status=$?; }`) to ensure failure is mandatory.
- Final `trap '' 0` disables failure trap after explicit success cleanup, preventing double-restore/log noise.

