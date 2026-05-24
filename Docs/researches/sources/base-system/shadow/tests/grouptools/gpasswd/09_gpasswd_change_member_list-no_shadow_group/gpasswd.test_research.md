# Research: sources/base-system/shadow/tests/grouptools/gpasswd/09_gpasswd_change_member_list-no_shadow_group/gpasswd.test

Source group: `group-005778-e929f18f9773`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [config.txt](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/gpasswd/09_gpasswd_change_member_list-no_shadow_group/config.txt)

- **Purpose**: Declares the test fixture assumptions for a `gpasswd` member-list update scenario where the target group initially has no members and no testsuite password setup.
- **Important symbols/config**:
  - Commented credentials for `root` and `myuser` indicate expected auth context in this test suite.
  - `user foo, in group users` is the key precondition; `foo` must exist and group `users` must be present.
- **Dependencies**: Relies on surrounding test harness/config loaders to materialize users/groups from this description.
- **Integration role**: Serves as human-readable scenario metadata paired with expected output files (`data/group`, `data/gshadow`) used by the shell test.
- **Risks**:
  - If fixture provisioning diverges from this declaration, `gpasswd -M foo users` could fail or produce mismatched expected files.
  - Comments may become stale versus actual generated fixture state.
- **Study notes**: Treat this file as declarative intent; verify actual fixture creation path in shared `common` scripts when debugging failures.

## [gpasswd.test](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/gpasswd/09_gpasswd_change_member_list-no_shadow_group/gpasswd.test)

- **Purpose**: End-to-end regression test that verifies `gpasswd -M` can set group members from empty to one member (`foo`) for `users`.
- **Important symbols/configuration**:
  - `set -e`: abort on first failing command.
  - `. ../../../common/config.sh` and `. ../../../common/log.sh`: imports test harness utilities.
  - `save_config` / `change_config` / `restore_config`: snapshot, apply test fixture, and rollback system auth files.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup + failure logging on exit unless cleared.
  - Core action: `gpasswd -M foo users`.
  - Verification: `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against expected fixture files.
- **Dependencies**:
  - External tools: `gpasswd`, Perl (`compare_file.pl`), shell runtime.
  - Harness scripts and fixture files under `../../../common`, `config/etc/*`, `data/*`.
  - Requires privileges/environment allowing temporary mutation of `/etc/*`.
- **Integration role**: One case in the `shadow` grouptools test matrix validating membership-list behavior when no shadow-group complexity is present.
- **Risks**:
  - High coupling to exact file content makes test sensitive to harmless formatting or ordering changes.
  - Direct `/etc/*` manipulation requires strict isolation; unsafe outside controlled test env.
  - Trap uses exit code `0` signal form; portable in POSIX shell, but behavior depends on proper trap clearing at success.
- **Study notes**:
  - The test asserts no unintended side effects on passwd/shadow while only group/gshadow membership should change.
  - Debug path: inspect diffs from `compare_file.pl` outputs first; then validate fixture stage in `change_config`.

