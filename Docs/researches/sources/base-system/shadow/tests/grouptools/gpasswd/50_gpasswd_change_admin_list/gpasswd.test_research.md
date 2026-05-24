# Research: sources/base-system/shadow/tests/grouptools/gpasswd/50_gpasswd_change_admin_list/gpasswd.test

Source group: `group-005934-07b26ad47a95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/50_gpasswd_change_admin_list/config.txt`

- **Purpose**: Test fixture notes describing the expected account/group setup before running the `gpasswd` admin-list test.
- **Important symbols/configuration**:
  - Comments document known passwords for `root` and `myuser` (test environment metadata).
  - Declares `user foo, in group users`, which is the precondition for assigning `foo` as group admin.
- **Dependencies**:
  - Consumed indirectly by the test harness via `change_config`/fixture loading (from shared test framework scripts).
- **Integration role**:
  - Provides human-readable baseline context for account/group state used by `gpasswd.test`.
- **Risks**:
  - If real fixture files under `config/etc/*` diverge from this note, the comment may mislead debugging.
  - Plaintext password hints in repo are acceptable for test-only data but should never be reused outside isolated CI/dev environments.
- **Study notes**:
  - This file is descriptive, not executable; actual enforcement comes from fixture files and common setup scripts.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/50_gpasswd_change_admin_list/gpasswd.test`

- **Purpose**: Verifies `gpasswd -A foo users` correctly updates group admin list from zero admins to one admin.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command error.
  - `. ../../../common/config.sh` and `. ../../../common/log.sh`: pulls shared fixture/logging functions.
  - `save_config`, `change_config`, `restore_config`: snapshot system files, apply test fixture, then restore.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on abnormal exit.
  - `compare_file.pl` checks exact expected state of `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - External command: `gpasswd`.
  - Shared test harness scripts in `tests/common/`.
  - Expected-output fixtures: `config/etc/passwd`, `config/etc/group`, `config/etc/shadow`, `data/gshadow`.
  - Perl comparator script `../../../common/compare_file.pl`.
- **Integration role**:
  - One scenario in Shadow’s grouptools test matrix, specifically admin-list mutation behavior.
  - Acts as regression coverage for correct file updates and no unintended changes to other account DB files.
- **Risks**:
  - Operates on real `/etc/*` paths; relies on harness isolation/privileges. Unsafe if run outside controlled test environment.
  - Strict file equality can be brittle if environment injects unrelated formatting/order differences.
  - Log message says “set the list of members” while command updates admins (`-A`), which can cause minor confusion.
- **Study notes**:
  - Test validates both positive action and side effects by checking all four account/group databases.
  - Success path explicitly disables trap at end (`trap '' 0`) after manual restore, preventing duplicate restore/logging.

