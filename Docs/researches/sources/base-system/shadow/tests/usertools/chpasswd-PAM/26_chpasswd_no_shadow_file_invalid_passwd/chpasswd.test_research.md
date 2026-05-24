# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/26_chpasswd_no_shadow_file_invalid_passwd/chpasswd.test

Source group: `group-007646-d44174a2d302`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/26_chpasswd_no_shadow_file_invalid_passwd/chpasswd.test`

### Purpose
Regression-style shell test for `chpasswd` behavior when `/etc/shadow` is missing and password updates are invalid. It verifies:
- `chpasswd` fails with exit status `1`.
- Expected error output is produced.
- Account database files are not modified unexpectedly.

### Important Symbols / Configuration
- `set -e`: aborts on unhandled command failures.
- `log_start`, `log_status`: test lifecycle logging (from `common/log.sh`).
- `save_config`, `change_config`, `restore_config`: fixture setup/teardown (from `common/config.sh`).
- `trap '... restore_config' 0`: ensures cleanup and marks failure unless explicitly cleared.
- Test input piped to `chpasswd`:
  - `nobody:test`
  - `lp:test2`
- Expected stderr baseline: `data/chpasswd.err`.
- File integrity checks via `../../../common/compare_file.pl`.

### Dependencies
- Shared test helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- System tools: `rm`, `diff`, `cat`, `test`, shell pipeline support.
- Runtime target binary: `chpasswd` (PAM-enabled context implied by path).

### Integration Role
Part of shadow’s usertools/PAM test suite; this case specifically guards error-path semantics when shadow database is absent. It confirms failure signaling and protects against partial writes to `/etc/passwd`, `/etc/group`, `/etc/gshadow`, while ensuring `/etc/shadow` remains absent.

### Risks / Fragility
- Hardcoded expectation `status == 1` may break if implementation changes exit codes while still semantically failing.
- Exact stderr diff can be brittle across localization/message wording changes.
- Test mutates critical account files under `/etc`; requires strict fixture isolation and reliable `restore_config`.
- Uses `set -e` plus `cmd && exit 1 || { status=$?; }` pattern; readable but subtle control flow.

### Study Notes
- Negative test pattern: intentionally provoke failure, capture stderr, assert both status and diagnostics.
- Good safety pattern: trap-based restoration plus explicit success path (`trap '' 0`).
- Confirms non-modification invariants, not only command failure, which is important for security-sensitive account tools.

