# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/14_chpasswd_password_encrypted/chpasswd.test

Source group: `group-007602-fb403c3f4b94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/14_chpasswd_password_encrypted/chpasswd.test`

### Purpose
Validates `chpasswd -e` behavior in the PAM-enabled test suite: it updates passwords for `nobody` and `lp`, then asserts only expected account database files changed (especially `/etc/shadow`).

### Important Symbols / Configuration
- `set -e`: fail fast on any command error.
- `cd $(dirname $0)`: anchors relative paths to test directory.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Exit trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Cleared at end with `trap '' 0` after explicit success + restore.

### Dependencies
- External command under test: `chpasswd` (with `-e`).
- Comparison utility: `../../../common/compare_file.pl`.
- Fixture files:
  - `config/etc/passwd`
  - `config/etc/group`
  - `data/shadow`
  - `config/etc/gshadow`

### Integration Role
This is a focused regression test in the `chpasswd-PAM` scenario set. It relies on shared harness scripts for environment snapshot/restore and uniform logging, then verifies filesystem-level outcomes against golden files.

### Risks / Fragility
- Hard dependency on test fixture state and exact file content formatting.
- Uses real `/etc/*` paths (assumed redirected/sandboxed by harness); unsafe if harness isolation fails.
- Input values (`test`, `test2`) are passed under `-e`; semantics depend on expected fixture behavior and may be non-obvious to readers.

### Study Notes
- This test is outcome-based: it does not inspect command output, only final account DB files.
- Success path explicitly restores config before disabling trap, preventing duplicate restore/logging on normal exit.
- Good companion files to read next: shared `common/config.sh` and `common/log.sh` to understand isolation and logging guarantees.

