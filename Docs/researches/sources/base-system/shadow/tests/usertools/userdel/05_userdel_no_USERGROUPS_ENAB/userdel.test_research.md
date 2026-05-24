# Research: sources/base-system/shadow/tests/usertools/userdel/05_userdel_no_USERGROUPS_ENAB/userdel.test

Source group: `group-007993-1ba473735d7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/05_userdel_no_USERGROUPS_ENAB/config.txt`

- **Purpose**: Scenario descriptor for the test case: user `foo` is in group `users` via `/etc/group` membership only.
- **Important symbols/configuration**:
  - `user foo`
  - `group users`
  - Membership source is explicitly `/etc/group` (not implied as a private user group definition).
- **Dependencies**: Consumed by the surrounding test harness/fixtures for this test directory.
- **Integration role**: Defines the precondition that drives expected `userdel` behavior when `USERGROUPS_ENAB` is disabled.
- **Risks**:
  - Very terse; if fixture generation/parsing expectations change, ambiguity could appear.
  - Assumes readers know how this text maps into concrete passwd/group fixture files.
- **Study notes**: Read together with `data/group` and `data/passwd` expected outputs to confirm exactly how `foo` is represented before deletion.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/05_userdel_no_USERGROUPS_ENAB/userdel.test`

- **Purpose**: End-to-end regression test asserting `userdel foo` does **not** remove the user’s group when `USERGROUPS_ENAB` is disabled.
- **Important symbols/configuration**:
  - `set -e`: fail-fast behavior.
  - Shared harness imports: `../../../common/config.sh`, `../../../common/log.sh`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`.
  - Failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`.
  - Core action: `userdel foo`.
  - Validation: `../../../common/compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shadow test common scripts (`config.sh`, `log.sh`, `compare_file.pl`).
  - System/user-management state files under `/etc`.
  - Fixture files under local `data/` directory.
- **Integration role**:
  - Part of `shadow` usertools test suite for `userdel` behavior under specific config toggles.
  - Verifies both account removal effects and non-removal of group entries in this mode.
- **Risks**:
  - Relies on exact file content diffs; brittle if unrelated defaults/formatting differ across environments.
  - Uses global `/etc/*` test state, so isolation/cleanup correctness is critical.
  - If `change_config` fails silently, test intent (`USERGROUPS_ENAB` disabled) may not actually be exercised.
- **Study notes**:
  - Confirm what `change_config` does in this test directory (likely flips `USERGROUPS_ENAB`).
  - Inspect `data/{passwd,group,shadow,gshadow}` to see precise expected post-`userdel` state.
  - Trap/restore pattern is central: ensures cleanup even on intermediate assertion failure.

