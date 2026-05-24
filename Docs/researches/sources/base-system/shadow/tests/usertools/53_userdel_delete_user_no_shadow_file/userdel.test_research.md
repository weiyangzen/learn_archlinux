# Research: sources/base-system/shadow/tests/usertools/53_userdel_delete_user_no_shadow_file/userdel.test

Source group: `group-007518-ae6246e58635`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt`
- **Purpose**: Defines the fixture state for this test case: user `foo` exists only in `/etc/group` membership data (“in group users according to /etc/group only”).
- **Important symbols/configuration**:
  - `foo`: target user to delete.
  - Implicit condition: no full shadow-account presence is required for this user in this scenario.
- **Dependencies**:
  - Consumed by shared test harness/config tooling (`change_config` from common scripts), not directly executable.
- **Integration role**:
  - Provides the precondition for `userdel.test` to validate `userdel` behavior when shadow state is missing.
- **Risks**:
  - Very minimal/implicit spec; if harness parsing assumptions change, this plain-text description may become ambiguous.
- **Study notes**:
  - This file encodes scenario intent, not assertions; assertions live in `userdel.test`.

### `userdel.test`
- **Purpose**: Regression test ensuring `userdel foo` succeeds even when `/etc/shadow` is absent.
- **Important symbols/configuration**:
  - `set -e`: fail-fast on command errors.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports environment mutation + logging helpers.
  - `save_config` / `restore_config` / `change_config`: snapshot, apply fixture, and cleanup account files.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup + failure logging on script exit unless cleared.
  - Core action: `rm -f /etc/shadow` then `userdel foo`.
  - Assertions via `../../common/compare_file.pl` against expected `data/*` for `passwd`, `group`, `gshadow`; explicit `test ! -f /etc/shadow`.
- **Dependencies**:
  - Shell runtime, `userdel` binary, common test harness scripts, `compare_file.pl`, and expected fixture files under `data/`.
- **Integration role**:
  - Part of shadow’s usertools test suite; validates robustness of account deletion logic under degraded system-file conditions.
- **Risks**:
  - Directly modifies real `/etc/*` paths, so safe execution depends entirely on harness isolation/restoration guarantees.
  - The log message typo (“not is shadow”) may reduce clarity when diagnosing failures.
- **Study notes**:
  - Success criteria are state-based (post-file comparisons), not just command exit code.
  - The script intentionally preserves missing `/etc/shadow` as final expected state, confirming no unintended recreation.

