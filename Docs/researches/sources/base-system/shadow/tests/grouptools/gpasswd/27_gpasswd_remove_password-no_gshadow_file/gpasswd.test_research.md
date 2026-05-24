# Research: sources/base-system/shadow/tests/grouptools/gpasswd/27_gpasswd_remove_password-no_gshadow_file/gpasswd.test

Source group: `group-005842-0c7fc1e5c39a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — test account/group fixture notes

- **Purpose**: Declares the fixture assumptions for this test case: no testsuite password, known root/myuser passwords, and a user membership statement (`user foo, in group users`).
- **Important symbols/configuration**:
  - Commented password lines document expected credential setup for the harness.
  - Membership line indicates `foo` belongs to `users`, which is the target group later passed to `gpasswd -r`.
- **Dependencies**: Indirectly depends on the broader test harness that provisions `/etc/{passwd,group,shadow}` from fixture data before the test runs.
- **Integration role**: Serves as human-readable scenario metadata alongside executable test logic; helps explain why `users` is manipulated and what account state is expected.
- **Risks/edge cases**:
  - This file is descriptive, not executable; drift is possible if comments no longer match actual fixture material in `config/` or `data/`.
  - Password comments may become stale and mislead debugging.
- **Study notes**:
  - Treat as scenario documentation, then verify real assertions from `gpasswd.test` plus expected files under `config/` and `data/`.

## `gpasswd.test` — remove group password when `/etc/gshadow` is absent

- **Purpose**: Validates that `gpasswd -r users` succeeds even when `/etc/gshadow` has been removed, and that core account DB files remain consistent.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `. ../../../common/config.sh` and `. ../../../common/log.sh`: imports harness functions (`save_config`, `change_config`, `restore_config`, logging).
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup + failure status on abnormal exit.
  - `rm -f /etc/gshadow`: key precondition for this test.
  - `gpasswd -r users`: operation under test.
  - `compare_file.pl` checks:
    - `config/etc/passwd` vs `/etc/passwd`
    - `data/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
  - `test ! -f /etc/gshadow`: asserts file is still absent after operation.
- **Dependencies**:
  - Shadow test harness scripts under `tests/common/`.
  - Perl comparator `../../../common/compare_file.pl`.
  - System tools: `gpasswd`, `rm`, `test`, POSIX `sh`.
  - Requires permissions to mutate `/etc/*` within test environment.
- **Integration role**: Regression/behavior test for group-password handling path in `gpasswd` when `gshadow` backend is missing; ensures no unintended writes to passwd/group/shadow and no gshadow recreation.
- **Risks/edge cases**:
  - Highly environment-sensitive: running outside isolated test root could alter host `/etc`.
  - Assumes `users` group exists in fixture and expected files are pre-staged correctly.
  - Because `set -e` is enabled, any transient harness/setup issue aborts early and may mask later assertions.
- **Study notes**:
  - Focus on whether `gpasswd -r` degrades gracefully without `gshadow`.
  - Compare with sibling tests that cover normal `gshadow` presence to understand intended fallback behavior boundaries.

