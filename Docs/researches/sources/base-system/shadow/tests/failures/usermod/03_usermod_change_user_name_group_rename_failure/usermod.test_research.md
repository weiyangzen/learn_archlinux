# Research: sources/base-system/shadow/tests/failures/usermod/03_usermod_change_user_name_group_rename_failure/usermod.test

Source group: `group-005592-f3c86ea81d45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/usermod/03_usermod_change_user_name_group_rename_failure/config.txt`
- **Purpose**: Defines initial group-state fixture for this failure test case.
- **Important symbols/configuration**:
  - `group foo, GID 1000`: baseline group entry expected before running `usermod`.
- **Dependencies**: Consumed by the test harness via `change_config`/fixture setup from shared scripts.
- **Integration role**: Provides the controlled `/etc/group` starting content so post-failure integrity checks can verify no unintended mutation.
- **Risks**:
  - Minimal fixture could miss edge cases (secondary groups, multiple members, unusual GIDs).
  - If parser expectations change, terse line format may become brittle.
- **Study notes**:
  - Cross-check how `change_config` maps this line into `config/etc/group`.
  - Verify whether this fixture is intentionally minimal for atomic failure-path isolation.

### `sources/base-system/shadow/tests/failures/usermod/03_usermod_change_user_name_group_rename_failure/usermod.test`
- **Purpose**: Validates that `usermod -l bar foo` correctly fails when writing `/etc/group` fails, and that account files remain consistent.
- **Important symbols/configuration**:
  - `set -e`: fail-fast behavior (with controlled exception around `usermod` call).
  - Shared harness imports: `../../../common/config.sh`, `../../../common/log.sh`.
  - Fault injection: `LD_PRELOAD=../../../common/rename_failure.so` with `FAILURE_PATH=/etc/group`.
  - Expected exit code: `status = 10`.
  - Golden-file comparisons:
    - stderr: `diff -au data/usermod.err tmp/usermod.err`
    - files: `compare_file.pl` against `data/passwd`, `config/etc/group`, `data/shadow`, `config/etc/gshadow`.
  - Cleanup/rollback safety: `save_config`, `restore_config`, trap on exit.
- **Dependencies**:
  - Runtime tool: `usermod`.
  - Preload library: `rename_failure.so` (simulated write/rename failure).
  - Harness utilities/scripts: `config.sh`, `log.sh`, `compare_file.pl`.
  - Fixture and expected outputs under `config/` and `data/`.
- **Integration role**:
  - Part of shadow’s failure-regression suite for username rename operations.
  - Ensures transactional behavior across passwd/group/shadow/gshadow when `/etc/group` update fails.
  - Confirms both error reporting and no partial on-disk state corruption.
- **Risks**:
  - Hard-coded exit code `10` may break if upstream error-code mapping changes.
  - Exact stderr diff is sensitive to wording/localization/output formatting changes.
  - Depends on preload-based fault injection semantics; platform/linker differences could affect reliability.
- **Study notes**:
  - Inspect `rename_failure.so` to confirm failure timing (rename/open/write stage).
  - Verify why `group`/`gshadow` expected files come from `config` while `passwd`/`shadow` come from `data` (likely intentional baseline split).
  - Check sibling failure tests for consistent exit-code/error-message conventions.

