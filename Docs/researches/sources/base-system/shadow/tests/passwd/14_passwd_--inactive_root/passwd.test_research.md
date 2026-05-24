# Research: sources/base-system/shadow/tests/passwd/14_passwd_--inactive_root/passwd.test

Source group: `group-006874-663964e89af3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/passwd/14_passwd_--inactive_root/passwd.test`

### Purpose
Regression/integration test for Shadow’s `passwd` tool verifying that **root can set inactive password days** via `passwd --inactive 10 foo`, and that only expected account database changes occur.

### Important Symbols / Configuration
- `set -e`: abort on first failing command.
- `cd $(dirname $0)`: run relative to test directory.
- Sourced helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Ensures cleanup/logging on abnormal exit.
- Core test action:
  - `passwd --inactive 10 foo > tmp/passwd.out`
- Assertions:
  - `diff -au data/passwd.out tmp/passwd.out` for CLI output
  - `compare_file.pl` checks:
    - `/etc/passwd` vs `config/etc/passwd`
    - `/etc/group` vs `config/etc/group`
    - `/etc/shadow` vs `data/shadow`
    - `/etc/gshadow` vs `config/etc/gshadow`

### Dependencies
- Runtime tools: `passwd`, `diff`, `cat`, shell builtins.
- Project scripts: `config.sh`, `log.sh`, `compare_file.pl`.
- Fixture files: `data/passwd.out`, `data/shadow`, `config/etc/{passwd,group,gshadow}`.
- Requires privilege/environment where modifying test-scoped `/etc/*` is supported by harness setup.

### Integration Role
Part of passwd test suite (`14_passwd_--inactive_root`) validating privileged account-management behavior and file-integrity side effects across passwd/group/shadow/gshadow after operation.

### Risks / Fragility
- Strict stdout diff can fail on distro/version/localization text differences in `passwd`.
- Hardcoded user `foo` requires fixture consistency.
- Test assumes deterministic shadow formatting and ordering.
- Trap on `0` (EXIT) must be cleared at success (`trap '' 0`), otherwise could double-handle cleanup in modified variants.

### Study Notes
- Good pattern for stateful system tests: snapshot -> mutate -> assert outputs/files -> restore.
- Notable that only `/etc/shadow` is expected to differ (`data/shadow`), while other account files are expected unchanged.
- Keep an eye on portability of `passwd` output when extending tests.

