# Research: sources/base-system/shadow/tests/failures/usermod/06_usermod_change_user_name_open_passwd_failure/usermod.test

Source group: `group-005604-e6d32f489c6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/usermod/06_usermod_change_user_name_open_passwd_failure/config.txt`

- **Purpose:** Minimal fixture input for this failure test case; declares a group entry used to build baseline account database files for the scenario.
- **Important symbols/configuration:** `group foo, GID 1000` is the only declared entity in this file.
- **Dependencies:** Consumed indirectly by shared test harness functions (`change_config`/`save_config` workflow from common scripts), which prepare `config/etc/*` and system file state for the test.
- **Integration role:** Provides deterministic initial identity data so `usermod -l bar foo` has a known target user/group context before fault injection.
- **Risks:** Very sparse fixture; if harness parsing rules change, this minimal config may stop producing the expected `/etc/*` baseline and cause misleading failures.
- **Study notes:** To fully understand fixture expansion, inspect the parser/fixture generator behind `change_config` in `tests/common/config.sh` and related helpers.

## `sources/base-system/shadow/tests/failures/usermod/06_usermod_change_user_name_open_passwd_failure/usermod.test`

- **Purpose:** Verifies `usermod` fails correctly when `/etc/passwd` cannot be opened for read/write during username change, and that no account files are modified.
- **Important symbols/configuration:**
  - `set -e` for strict shell failure handling.
  - `log_start`, `log_status` for harness logging.
  - `save_config`, `change_config`, `restore_config` for test environment setup/teardown.
  - `trap '... restore_config' 0` ensures cleanup on early failure.
  - Fault injection: `LD_PRELOAD=../../../common/open_RDWR_failure.so` with `FAILURE_PATH=/etc/passwd`.
  - Command under test: `usermod -l bar foo`.
  - Expected exit status: `1`.
  - Expected stderr golden file: `data/usermod.err`.
  - Integrity checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies:**
  - Shared shell libs: `../../../common/config.sh`, `../../../common/log.sh`.
  - Preload shim library: `open_RDWR_failure.so`.
  - Perl comparator: `../../../common/compare_file.pl`.
  - Golden output file: `data/usermod.err`.
  - Writable `tmp/` directory for captured stderr.
- **Integration role:** Part of the `shadow` negative/failure test suite, asserting robust error reporting plus transactional safety (no partial writes) under low-level I/O failure.
- **Risks:**
  - Depends on dynamic loader/preload behavior; restricted environments may block `LD_PRELOAD`.
  - Error-message diff can be brittle across localization or wording changes.
  - Hardcoded exit code `1` may fail if upstream semantics change while still indicating failure.
- **Study notes:**
  - The `&& exit 1 || { status=$?; }` pattern enforces that success is treated as test failure and captures the real failing status.
  - This case is valuable for regression testing around atomicity: it checks all four account-related files remain unchanged, not just `/etc/passwd`.

