# Research: sources/base-system/shadow/tests/usertools/usermod/36_usermod_move_homedir_existing_dir/usermod.test

Source group: `group-008154-ac600e840d7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/36_usermod_move_homedir_existing_dir/config.txt`
- **Purpose:** Minimal precondition fixture declaring that user `foo` must already exist before the test runs.
- **Important symbols/configuration:** Single directive: `user foo exists`.
- **Dependencies:** Consumed by the shadow test harness (`common/config.sh` flow in the test script).
- **Integration role:** Ensures `usermod` is exercised on an existing account, isolating behavior of `-m -d` when destination home already exists.
- **Risks:** If harness interpretation of this config changes, the test may fail for setup reasons rather than `usermod` logic.
- **Study notes:** This file is declarative only; all behavioral assertions live in `usermod.test`.

### `sources/base-system/shadow/tests/usertools/usermod/36_usermod_move_homedir_existing_dir/usermod.test`
- **Purpose:** Regression/behavior test verifying `usermod -m -d /home/foo2 foo` fails when target home directory already exists, without mutating account databases or home contents.
- **Important symbols/configuration:**
  - `set -e`: fail-fast shell behavior.
  - `save_config` / `change_config` / `restore_config`: harness-managed system file sandboxing.
  - `trap ... 0`: cleanup + failure logging on any exit until explicitly cleared.
  - Expected exit status: `12`.
  - Expected stderr compared against `data/usermod.err`.
  - File integrity checks: `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
  - Filesystem state checks: both `/home/foo` and `/home/foo2` remain; directory listings matched via `stat | sort` against fixture files.
- **Dependencies:**
  - Harness libs: `../../../common/config.sh`, `../../../common/log.sh`.
  - Helper tool: `../../../common/compare_file.pl`.
  - System tools: `usermod`, `diff`, `stat`, `chown`, `mkdir`, `rm`.
  - Fixture files under `data/` and `config/etc/`.
- **Integration role:** Negative-path coverage for `usermod` move-home semantics; protects against unintended side effects in account DB files and on-disk homes when operation should be rejected.
- **Risks:**
  - Hard-coded status `12` can be version-specific and may break if exit-code mapping changes.
  - Stderr diff is strict; wording/localization changes can cause false failures.
  - Uses real `/home/foo*` paths; environment contamination possible outside isolated test contexts.
  - `stat` output format/locale differences could affect fixture comparison portability.
- **Study notes:**
  - The `usermod ... && exit 1 || { status=$?; }` pattern intentionally captures failure code while ensuring success path fails the test.
  - This test asserts both **no metadata change** and **no data movement**, which is stronger than checking exit code alone.

