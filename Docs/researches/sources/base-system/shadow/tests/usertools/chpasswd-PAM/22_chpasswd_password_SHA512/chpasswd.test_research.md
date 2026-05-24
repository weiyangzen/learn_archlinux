# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/22_chpasswd_password_SHA512/chpasswd.test

Source group: `group-007630-db7fe6af270f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/22_chpasswd_password_SHA512/chpasswd.test`

### Purpose
Validates that `chpasswd` supports `--crypt-method SHA512` and writes expected password hashes to `/etc/shadow` without unintended changes to other account databases.

### Important symbols / configuration
- `set -e`: aborts on first failing command.
- `log_start`, `log_status`: test lifecycle logging from `../../../common/log.sh`.
- `save_config`, `change_config`, `restore_config`: test fixture setup/teardown from `../../../common/config.sh`.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: fail-safe cleanup + failure status on script exit.
- Main action:
  - Pipes:
    - `nobody:test`
    - `lp:test2`
  - into `chpasswd --crypt-method SHA512`.
- Verification via `../../../common/compare_file.pl` against expected fixtures:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `config/etc/group`
  - `/etc/shadow` vs `data/shadow`
  - `/etc/gshadow` vs `config/etc/gshadow`
- Success path explicitly logs success, restores config, then clears trap (`trap '' 0`).

### Dependencies
- Shell environment with `sh`.
- Local test harness scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- System tools/files:
  - `chpasswd`
  - writable `/etc/{passwd,group,shadow,gshadow}` in test environment.

### Integration role
Part of shadow’s PAM/usertools test suite; this case specifically checks deterministic SHA-512 password update behavior for `chpasswd` and ensures only expected account DB changes occur.

### Risks / fragility
- Requires privileged/system-level file mutation; unsafe outside isolated test env.
- Fixture strictness (`compare_file.pl`) can fail on environment drift (extra users/groups, formatting differences).
- Dependence on exact hash output/ordering in `data/shadow` may be sensitive to implementation or config differences.

### Study notes
- This is an end-to-end behavioral test, not unit-level.
- The script pattern (`save_config` + exit trap + explicit final restore) is the core reliability mechanism.
- Focus area for related tests: crypt method coverage and whether non-shadow files remain untouched after password changes.

