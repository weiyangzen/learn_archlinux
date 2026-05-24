# Research: sources/base-system/shadow/tests/usertools/usermod/37_usermod_move_nonexistent_homedir/usermod.test

Source group: `group-008158-0cc1879e9b20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/37_usermod_move_nonexistent_homedir/config.txt`
- **Purpose:** Declares initial fixture state: user `foo` must already exist before test execution.
- **Important symbols/config:** Single directive `user foo exists`; likely consumed by the shared test harness to provision `/etc/{passwd,shadow,group,gshadow}` baseline.
- **Dependencies:** Relies on upstream parser/fixture loader in the Shadow test framework (not shown here).
- **Integration role:** Provides precondition for `usermod.test`; without this, `usermod -m -d ... foo` is invalid.
- **Risks:** Minimal on its own; semantic mismatch if harness directive syntax changes.
- **Study notes:** This file is declarative test metadata, not executable logic.

### `sources/base-system/shadow/tests/usertools/usermod/37_usermod_move_nonexistent_homedir/usermod.test`
- **Purpose:** Verifies `usermod -m -d /home/foo2 foo` behavior when old home (`/home/foo`) does not exist: account metadata should update, but neither old nor new home dirs should be created.
- **Important symbols/configuration:**
  - `set -e` for fail-fast.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`.
  - Failure trap: logs failure, restores config, removes `/home/foo` and `/home/foo2`.
  - Assertions via `compare_file.pl` against expected passwd/group/shadow/gshadow snapshots.
  - Filesystem assertions: `test ! -d /home/foo` and `test ! -d /home/foo2`.
- **Dependencies:**
  - External command: `usermod`.
  - Shared scripts/utilities: `config.sh`, `log.sh`, `compare_file.pl`.
  - Expected data files under `data/` and `config/etc/`.
- **Integration role:** Regression test in Shadow’s `usermod` suite for a specific edge case (moving to new home when source home is absent), validating both account DB consistency and non-creation side effects.
- **Risks:**
  - Test mutates system account files and home paths; safe execution depends on isolated test environment/container.
  - Hardcoded cleanup paths (`/home/foo`, `/home/foo2`) could be dangerous outside controlled fixtures.
  - Assumes fixture user `foo` exists and environment allows privileged account modification.
- **Study notes:** The key behavioral contract here is that `-m` does not force directory creation if nothing exists to move; only `/etc/passwd` home path changes while group/shadow state remains expected.

