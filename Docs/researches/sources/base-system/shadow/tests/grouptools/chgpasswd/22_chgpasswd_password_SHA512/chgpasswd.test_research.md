# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/22_chgpasswd_password_SHA512/chgpasswd.test

Source group: `group-005716-1cd5f410ddd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/22_chgpasswd_password_SHA512/chgpasswd.test`

### Purpose
Validates that `chgpasswd` supports `--crypt-method SHA512` and updates account passwords with SHA-512 hashes while leaving unrelated account/group state consistent with expected fixtures.

### Important symbols / configuration
- `set -e`: fail fast on any command error.
- `cd $(dirname $0)`: runs relative to test directory.
- `../../../common/config.sh`, `../../../common/log.sh`: shared test harness for config setup/teardown and logging.
- `log_start`, `log_status`: standardized test lifecycle reporting.
- `save_config` / `change_config` / `restore_config`: snapshot, apply test config, and rollback.
- `trap '...; restore_config' 0`: ensures restoration on exit; initially reports failure unless success path clears/replaces trap.
- Test action:
  - Input piped to `chgpasswd --crypt-method SHA512`:
    - `nogroup:test`
    - `lp:test2`
- Verification via `../../../common/compare_file.pl` against expected files:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `data/gshadow` vs `/etc/gshadow`

### Dependencies
- Runtime tools: `sh`, `chgpasswd`, Perl script `compare_file.pl`.
- Harness scripts: `common/config.sh`, `common/log.sh`.
- Fixture files under `config/etc/*` and `data/gshadow`.
- Requires permission to modify/read `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` (typically root or test sandbox with elevated rights).

### Integration role
Part of Shadow’s `grouptools/chgpasswd` test suite; specifically a crypt-method coverage case (`22_..._SHA512`) ensuring deterministic behavior and file-level correctness after password updates.

### Risks / edge concerns
- Environment-sensitive: dangerous outside isolated test env because it writes real `/etc/*`.
- Trap behavior defaults to logging failure unless success path reaches `log_status ... "SUCCESS"` and disables trap.
- Depends on presence of accounts `nogroup` and `lp` in test fixture state.
- File comparison is strict; harmless format/environment differences can fail test.

### Study notes
- This test checks end-state files, not just command exit status.
- Naming suggests regression/feature coverage for SHA-512 hash generation path in `chgpasswd`.
- To understand fixture expectations, next useful files are:
  - `../../../common/config.sh`
  - `config/etc/{passwd,group,shadow}`
  - `data/gshadow`

