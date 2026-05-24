# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/18_chpasswd_password_DES/chpasswd.test

Source group: `group-007614-3f198205162f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/chpasswd-PAM/18_chpasswd_password_DES/chpasswd.test`

### Purpose
Regression/integration test validating that `chpasswd` can set user passwords using `--crypt-method DES`, and that resulting account database files match expected fixtures.

### Important symbols and configuration
- `set -e`: aborts on first command failure.
- `cd $(dirname $0)`: runs relative to test directory.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Logging hooks:
  - `log_start "$0" ...`
  - `log_status "$0" "SUCCESS|FAILURE"`
- Environment lifecycle:
  - `save_config`, `change_config`, `restore_config`
  - `trap '... restore_config' 0` ensures cleanup and failure status on exit unless cleared.
- Test action:
  - Pipes two `user:password` lines to `chpasswd --crypt-method DES`.
- Verification:
  - `compare_file.pl` compares expected vs live:
    - `config/etc/passwd` vs `/etc/passwd`
    - `config/etc/group` vs `/etc/group`
    - `data/shadow` vs `/etc/shadow`
    - `config/etc/gshadow` vs `/etc/gshadow`

### Dependencies
- Runtime tools: `sh`, `chpasswd`, Perl script `compare_file.pl`.
- Test harness functions from shared `common/*.sh`.
- Fixture files under local `config/` and `data/`.
- Requires writable test-managed `/etc/{passwd,group,shadow,gshadow}` context (likely sandboxed by harness).

### Integration role
Part of the Shadow `usertools/chpasswd-PAM` test suite; this specific case targets DES hashing behavior and checks full account DB consistency, not just hash generation.

### Risks / fragility
- DES support may be disabled by policy/build/PAM/libcrypt settings, causing expected failures on hardened systems.
- Full-file comparisons are brittle to unrelated formatting/default-entry drift.
- Test assumes specific baseline users (`nobody`, `lp`) and deterministic shadow output in fixture.

### Study notes
- Cleanup pattern is strict: trap-on-exit failure by default, then explicit success path clears trap (`trap '' 0`).
- Useful reference for adding new crypt-method tests: same scaffold, swap `--crypt-method` and shadow fixture.

