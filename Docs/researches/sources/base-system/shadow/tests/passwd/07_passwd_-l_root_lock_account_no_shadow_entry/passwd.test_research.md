# Research: sources/base-system/shadow/tests/passwd/07_passwd_-l_root_lock_account_no_shadow_entry/passwd.test

Source group: `group-006853-211d25addd1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/passwd/07_passwd_-l_root_lock_account_no_shadow_entry/passwd.test`

### Purpose
Validates that `passwd -l foo` can lock an account password when the account is managed via `/etc/passwd` (no shadow entry scenario), and that it prints the expected output while leaving unrelated account DB files unchanged except expected `/etc/passwd` edits.

### Important symbols / configuration
- `set -e`: fail fast on command errors.
- `cd $(dirname $0)`: run relative to test directory.
- Sourced helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Test lifecycle functions/macros:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Ensures cleanup and failure status on premature exit.
- Main action:
  - `passwd -l foo > tmp/passwd.out`
- Assertions:
  - `diff -au data/passwd.out tmp/passwd.out` (CLI output exact match)
  - `../../common/compare_file.pl ...` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

### Dependencies
- Runtime tools: `passwd`, `diff`, `cat`, `rm`, POSIX shell.
- Project test utilities:
  - `common/config.sh`, `common/log.sh`
  - `common/compare_file.pl`
- Fixture files:
  - `data/passwd.out`, `data/passwd`
  - `config/etc/group`, `config/etc/shadow`, `config/etc/gshadow`.

### Integration role
Part of the `shadow` passwd test suite; this case specifically targets lock behavior in a non-shadow-entry path and enforces both user-visible output contract and filesystem/account-database state contract.

### Risks / brittleness
- Output-string exactness via `diff` can be locale/version-sensitive (`passwd` message text changes break test).
- Hardcoded user `foo` assumes fixture setup by `change_config`.
- Uses trap on signal `0` (EXIT); correctness depends on helper scripts being idempotent and robust.
- Writes to `tmp/passwd.out`; requires writable test directory.

### Study notes
- This test is stateful and fixture-driven: it snapshots system account files, mutates them, then compares exact expected final state.
- Strong regression guard: verifies no unintended changes to `group`, `shadow`, `gshadow` for this scenario.
- The explicit success path (`log_status ... "SUCCESS"; restore_config; trap '' 0`) intentionally disables failure trap after clean completion.

