# Research: sources/base-system/shadow/tests/usertools/28_usermod-c_locked_group/usermod.test

Source group: `group-007418-4299a9c4154d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/28_usermod-c_locked_group/config.txt`

- **Purpose**
  - Declares precondition for the test: `user foo exists.`
- **Important symbols/config**
  - Single fixture statement used by the test harness to seed/validate account state before execution.
- **Dependencies**
  - Depends on surrounding shadow test framework conventions for parsing this config file.
- **Integration role**
  - Ensures `usermod -c "new comment" foo` has a valid target user.
- **Risks**
  - If fixture loading fails or `foo` is absent, test failure may be misattributed to lock-handling behavior instead of setup.
- **Study notes**
  - This file is intentionally minimal; behavior is driven mostly by `usermod.test` and common harness scripts.

### FILE: `sources/base-system/shadow/tests/usertools/28_usermod-c_locked_group/usermod.test`

- **Purpose**
  - Regression/behavior test asserting `usermod -c` should succeed even when `/etc/group` is locked (`/etc/group.lock` present), because comment changes target passwd metadata.
- **Important symbols/configuration**
  - `set -e`: abort on first failing command.
  - `log_start` / `log_status`: test lifecycle reporting.
  - `save_config`, `change_config`, `restore_config`: snapshot/apply/restore system account files for isolated test execution.
  - `trap ... 0`: cleanup + failure status on exit unless cleared at success end.
  - `touch /etc/group.lock`: simulates group-file lock contention.
  - `usermod -c "new comment" foo`: operation under test.
  - `compare_file.pl` checks expected vs actual:
    - `data/passwd` vs `/etc/passwd` (expected change)
    - `config/etc/group`, `config/etc/shadow`, `config/etc/gshadow` vs live files (expected unchanged)
- **Dependencies**
  - Shell harness files: `../../common/config.sh`, `../../common/log.sh`.
  - Perl comparator: `../../common/compare_file.pl`.
  - System tools/files: `usermod`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, lock file path semantics.
- **Integration role**
  - Part of shadow `usertools` suite, validating lock-scope correctness and preventing over-broad locking checks in `usermod`.
- **Risks**
  - Requires privileges to write `/etc/*` and create/remove `/etc/group.lock`.
  - Host contamination risk if cleanup fails; mitigated by trap + restore flow.
  - `set -e` plus external tool differences can make failures abrupt with limited diagnostics.
- **Study notes**
  - Core assertion is negative coupling: group lock must not block passwd-comment update.
  - Test explicitly verifies non-target files remain unchanged, strengthening regression coverage beyond command exit status.

