# Research: sources/base-system/shadow/tests/usertools/15_usermod_change_supplementary_groups/usermod.test

Source group: `group-007366-7a91b9feb7f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/15_usermod_change_supplementary_groups/config.txt`

- **Purpose**: Defines the initial fixture state for user `foo` across `/etc/group` and `/etc/gshadow` before running the `usermod -G` test.
- **Important symbols/configuration**:
  - `user foo, in group users (only in /etc/group)`
  - `user foo, in group tty (only in /etc/gshadow)`
  - `user foo, in group floppy`
  - `user foo, admin of group disk`
  - `user foo, admin and member of group fax`
  - `user foo, admin and member of group cdrom (only in /etc/gshadow)`
- **Dependency/assumption signals**:
  - Explicitly encodes inconsistent group vs gshadow membership/admin data to test reconciliation behavior.
  - Requires `change_config` (from common harness) to materialize this scenario into system files.
- **Integration role**:
  - Input fixture consumed by the test harness for `15_usermod_change_supplementary_groups`.
  - Drives expected post-`usermod` cleanup/update verification against `data/group` and `data/gshadow`.
- **Risks**:
  - If fixture parser semantics differ, “only in /etc/group” / “only in /etc/gshadow” cases may not be represented correctly.
  - Admin/member dual-role groups (`fax`, `cdrom`) are edge cases; regressions may hide if expected files are stale.
- **Study notes**:
  - This fixture targets both membership and group-admin metadata behavior, not just simple supplementary membership.
  - Focus review on how `usermod -G` should affect membership vs admin lists in `gshadow`.

## FILE: `sources/base-system/shadow/tests/usertools/15_usermod_change_supplementary_groups/usermod.test`

- **Purpose**: End-to-end regression test verifying that `usermod -G bin,daemon foo` rewrites supplementary groups as expected.
- **Important symbols/configuration**:
  - `set -e`: abort on first failing command.
  - Harness imports: `../../common/config.sh`, `../../common/log.sh`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`.
  - Failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`.
  - Assertions via `../../common/compare_file.pl` against:
    - `config/etc/passwd` vs `/etc/passwd`
    - `data/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `data/gshadow` vs `/etc/gshadow`
- **Dependencies**:
  - System tool: `usermod`.
  - Perl comparator script and shared test harness scripts.
  - Writable `/etc/{passwd,group,shadow,gshadow}` in test environment (likely isolated/containerized).
- **Integration role**:
  - Part of `shadow` usertools test suite; validates cross-file consistency after supplementary-group replacement.
  - Confirms no unintended changes to passwd/shadow while enforcing expected group/gshadow mutations.
- **Risks**:
  - Highly environment-sensitive if not sandboxed; directly manipulates real account databases.
  - `set -e` plus trap improves safety, but abrupt process termination outside shell trap semantics could leave modified state.
  - Test verifies exact file content; brittle if formatting/order rules change upstream.
- **Study notes**:
  - Key behavior under test is replacement (`-G`) semantics, not append (`-aG`).
  - Compare expected `data/group` and `data/gshadow` closely to understand intended handling of preexisting inconsistent entries from fixture.

