# Research: sources/base-system/shadow/tests/failures/useradd/10_useradd_rename_defaults_backup_failure/useradd.test

Source group: `group-005498-512685584c8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/useradd/10_useradd_rename_defaults_backup_failure/config.txt`
- **Purpose**: Test fixture seed for account database state; ensures a known `group` entry exists before running failure-injection scenario.
- **Important symbols/configuration**:
  - `group foo, GID 1000`: declares expected initial group state used by test harness config setup.
- **Dependencies**:
  - Consumed indirectly by shared test setup (`save_config`/`change_config`) in common scripts.
- **Integration role**:
  - Provides deterministic baseline so `useradd -D -g 10` behavior can be validated without unrelated group-file variance.
- **Risks**:
  - If harness parsing rules for `config.txt` differ from assumed format, fixture may not apply correctly.
  - Hard-coded GID (`1000`) can conflict with host/test-image assumptions if isolation is weak.
- **Study notes**:
  - Verify how `common/config.sh` maps this declarative line into `/etc/group`; this file alone does not show parser semantics.

### `sources/base-system/shadow/tests/failures/useradd/10_useradd_rename_defaults_backup_failure/useradd.test`
- **Purpose**: Negative-path regression test proving `useradd -D` returns failure when backup creation for `/etc/default/useradd` rename path fails.
- **Important symbols/configuration**:
  - `set -e`: abort on unexpected command failures.
  - `LD_PRELOAD=../../../common/link_failure.so` with `FAILURE_PATH=/etc/default/useradd-`: injects syscall/link failure on backup target.
  - `trap '... restore_config' 0`: cleanup + failure logging on exit unless explicitly cleared.
  - Expected exit status: `1`.
  - Error assertion: `diff -au data/useradd.err tmp/useradd.err`.
- **Dependencies**:
  - Shared harness: `../../../common/config.sh`, `../../../common/log.sh`, `save_config`, `change_config`, `restore_config`, logging helpers.
  - Failure injector shared object: `link_failure.so`.
  - Verification utility: `../../../common/compare_file.pl`.
  - Golden stderr file: `data/useradd.err`.
- **Integration role**:
  - Part of `shadow` failure-suite for `useradd`; guards transactional safety and user-visible diagnostics when default-config update cannot safely create backup.
  - Also validates no unintended mutation of `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Risks**:
  - Fragile to stderr wording changes/localization due to strict `diff` against golden output.
  - Depends on LD_PRELOAD behavior; may be sensitive to platform loader/security settings.
  - Assumes backup path naming (`/etc/default/useradd-`) remains implementation-consistent.
- **Study notes**:
  - This test is specifically about **defaults update failure handling**, not user creation.
  - Cleanup discipline is strong: trap defaults to failure, then switched off only after explicit success path.

