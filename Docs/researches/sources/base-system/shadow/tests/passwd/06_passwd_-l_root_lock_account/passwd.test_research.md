# Research: sources/base-system/shadow/tests/passwd/06_passwd_-l_root_lock_account/passwd.test

Source group: `group-006850-af582b809ebd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/passwd/06_passwd_-l_root_lock_account/passwd.test`

### Purpose
Validates that running `passwd -l foo` as root correctly locks user `foo`’s password and produces expected output, while leaving unrelated account database files unchanged.

### Important symbols / configuration
- `set -e`: aborts on first failing command.
- `cd $(dirname $0)`: runs relative to test directory.
- Sourced helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Logging lifecycle:
  - `log_start "$0" ...`
  - `log_status "$0" "SUCCESS"` / trap-driven `"FAILURE"`.
- Environment/state control:
  - `save_config`, `change_config`, `restore_config`.
- Exit trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup on failure/early exit.

### Dependencies
- External command under test: `passwd` (with `-l` lock flag).
- Validation tools:
  - `diff -au`
  - `../../common/compare_file.pl`
- Expected fixtures:
  - `data/passwd.out` (expected CLI output)
  - `data/shadow` (expected post-lock shadow content)
  - Baseline config files under `config/etc/*`.
- Writable temp path: `tmp/passwd.out`.

### Integration role
Part of the `shadow` passwd test suite; this case specifically covers privileged account locking behavior and file-level side effects across `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

### Risks / fragility
- Exact output match via `diff` is brittle across localization/version text changes.
- Assumes test harness can safely redirect and compare real `/etc/*` paths under controlled test config.
- Trap uses signal `0` (EXIT); script must clear trap (`trap '' 0`) to avoid false failure logging after success path.

### Study notes
- Only `/etc/shadow` is expected to change (`data/shadow`), while passwd/group/gshadow should remain baseline (`config/etc/...`).
- Good pattern for destructive-account tests: snapshot config, mutate, assert message + file deltas, restore always.

