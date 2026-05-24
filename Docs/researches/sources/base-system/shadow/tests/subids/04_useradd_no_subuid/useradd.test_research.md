# Research: sources/base-system/shadow/tests/subids/04_useradd_no_subuid/useradd.test

Source group: `group-006990-abdc79e544c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/04_useradd_no_subuid/config.txt`

- **Purpose**: No per-test configuration overrides are provided in this file.
- **Important symbols/configuration**: None (empty file).
- **Dependencies**: Indirect only; behavior depends on shared test harness defaults from `../../common/config.sh`.
- **Integration role**: Acts as a placeholder in the test-case directory, indicating this case relies on common setup rather than local config.
- **Risks**: If future test behavior needs local tuning, this empty file may hide that no explicit overrides exist.
- **Study notes**: Treat this case as “shared-config only”; do not assume hidden parameters from this file.

## FILE: `sources/base-system/shadow/tests/subids/04_useradd_no_subuid/useradd.test`

- **Purpose**: Validates that `useradd` still updates `/etc/subgid` when `/etc/subuid` is missing, and does **not** recreate `/etc/subuid`.
- **Important symbols/configuration**:
  - `set -e`: abort on first failing command.
  - `trap ... 0`: EXIT trap for failure logging + config restore.
  - Shared harness calls: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Assertions:
    - `rm -f /etc/subuid`
    - `useradd foo`
    - Golden-file checks via `../../common/compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
    - `diff -au data/subgid /etc/subgid`
    - `test ! -f /etc/subuid`
- **Dependencies**:
  - Shell + coreutils (`rm`, `diff`, `test`), `useradd`.
  - Test harness scripts in `../../common/`.
  - Expected fixtures in local `data/`.
  - Privileged/system-test environment (writes to `/etc/*`).
- **Integration role**: One scenario in the `subids` test suite ensuring shadow’s subid behavior is robust under partial-file presence.
- **Risks**:
  - Highly environment-sensitive (must control `/etc` state).
  - Assumes deterministic fixture outcomes for user/group DB files.
  - EXIT trap style (`trap ... 0`) is portable but older; behavior depends on shell compatibility.
- **Study notes**:
  - This is a regression-style system test, not unit-level.
  - Core semantic being tested: absence of `/etc/subuid` should not block `/etc/subgid` allocation path for `useradd`.

