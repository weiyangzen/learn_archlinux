# Research: sources/base-system/shadow/tests/grouptools/groupmod/25_groupmod_change_gid_change_primary_group_error_locked_passwd/groupmod.test

Source group: `group-006253-024051bf5071`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/25_groupmod_change_gid_change_primary_group_error_locked_passwd/groupmod.test`

### Purpose
Validates that `groupmod` refuses to change a group GID when `/etc/passwd` is lock-protected, and that it fails cleanly without mutating account databases.

### Important symbols / configuration
- `set -e`: aborts on unexpected command failures.
- Shared test harness:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
  - `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`
- Failure trap:
  - `trap '... restore_config; rm -f /etc/passwd.lock' 0`
  - Ensures cleanup and marks failure unless script reaches explicit success path.
- Lock simulation:
  - `touch /etc/passwd.lock`
- Command under test:
  - `groupmod -g 1001 foo 2>tmp/groupmod.err`
- Expected result:
  - non-zero exit, specifically `status == 10`
  - stderr matches fixture: `diff -au data/groupmod.err tmp/groupmod.err`
- State integrity checks:
  - `compare_file.pl` against baseline for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`

### Dependencies
- Runtime tools: `groupmod`, `diff`, shell utilities (`touch`, `cat`, `rm`, `test`)
- Test framework scripts: `common/config.sh`, `common/log.sh`, `common/compare_file.pl`
- Fixture files:
  - `data/groupmod.err`
  - `config/etc/{passwd,group,shadow,gshadow}`

### Integration role
Part of Shadow’s `grouptools/groupmod` regression suite; this case enforces lock-handling semantics and protects against regressions where `groupmod` might proceed despite passwd lock contention.

### Risks / fragility
- Assumes stable exit code `10`; behavior changes in `groupmod` could break test without functional regression.
- Depends on exact stderr text (`diff` against fixture), so message wording/localization changes can fail test.
- Creates/removes `/etc/passwd.lock`; requires isolated test environment and correct permissions.
- Trap is critical; interrupted runs outside normal trap flow could leave lock artifacts.

### Study notes
- The test intentionally expects command failure (`&& exit 1 || status=$?`) and then asserts precise failure mode.
- It checks both *error signaling* (code + message) and *no side effects* (all account files unchanged), which is a strong pattern for negative-path system tool tests.

