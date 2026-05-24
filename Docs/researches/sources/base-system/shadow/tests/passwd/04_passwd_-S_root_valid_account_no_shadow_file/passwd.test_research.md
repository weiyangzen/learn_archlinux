# Research: sources/base-system/shadow/tests/passwd/04_passwd_-S_root_valid_account_no_shadow_file/passwd.test

Source group: `group-006844-9ed9bbba9742`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/passwd/04_passwd_-S_root_valid_account_no_shadow_file/passwd.test`

- **Purpose**: Validates `passwd -S foo` behavior when run as root for a valid account in an environment where `/etc/shadow` is intentionally missing. Confirms reporting output and ensures no unintended account database mutations.
- **Test flow**:
  - Enables strict failure mode with `set -e`.
  - Loads shared harness helpers: `../../common/config.sh` and `../../common/log.sh`.
  - Calls `save_config`, installs failure trap, then `change_config` to stage fixture files.
  - Deletes `/etc/shadow`.
  - Runs `passwd -S foo`, captures output to `tmp/passwd.out`, and diffs against golden file `data/passwd.out`.
  - Verifies `/etc/passwd`, `/etc/group`, and `/etc/gshadow` match expected fixture copies.
  - Asserts `/etc/shadow` remains absent.
  - Logs success, restores config, and clears trap.
- **Important symbols/configuration**:
  - `log_start`, `log_status`: structured test logging.
  - `save_config` / `change_config` / `restore_config`: test environment lifecycle control.
  - `trap '... restore_config' 0`: guarantees rollback on failure/exit.
  - `../../common/compare_file.pl`: canonical file-content comparator for system account files.
- **Dependencies**:
  - Shell + coreutils (`rm`, `diff`, `cat`, `test`).
  - `passwd` binary under test.
  - Harness scripts under `tests/common/`.
  - Fixture data: `data/passwd.out`, `config/etc/*`.
- **Integration role**:
  - Part of shadow suite coverage for edge/compat behavior when shadow database is absent.
  - Guards against regressions in read-only status reporting path (`-S`) and protects integrity of NSS/account files during query operations.
- **Risks / fragility**:
  - Output diff is exact; message formatting/localization changes can break test.
  - Assumes account `foo` exists in staged config.
  - Relies on direct manipulation of `/etc/*`; correctness depends on harness isolation.
- **Study notes**:
  - This is a **non-mutating command validation** pattern: run query, compare stdout, then assert all account files unchanged.
  - The explicit `/etc/shadow` absence check is key: validates both precondition persistence and absence of side effects that recreate it.

