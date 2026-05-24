# Research: sources/base-system/shadow/tests/grouptools/gpasswd/18_gpasswd_change_member_list-no_gshadow_file/gpasswd.test

Source group: `group-005814-23b9390645dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/18_gpasswd_change_member_list-no_gshadow_file/config.txt`

- **Purpose**: Defines test fixture assumptions for a `gpasswd` scenario where group membership is modified while `/etc/gshadow` is absent.
- **Important data/config**:
  - Commented credential notes (`root`, `myuser`) indicate expected account setup in the test environment.
  - Explicit state line: `user foo, in group users` gives the precondition for membership change tests.
- **Dependencies**: Consumed indirectly by shared test harness scripts (`change_config`/fixture setup), not by shell execution directly.
- **Integration role**: Acts as human-readable and/or harness-readable baseline metadata for this test case directory; complements expected output files (`data/group`, `config/etc/*`) used in assertions.
- **Risks / edge cases**:
  - If fixture semantics drift from actual setup logic in common scripts, comments may become misleading.
  - Ambiguity: file does not declare machine-parse format explicitly, so its enforcement depends on external harness behavior.
- **Study notes**:
  - Verify how `change_config` interprets per-test `config.txt` (if at all) before relying on it as authoritative preconditions.
  - Cross-check with neighboring tests to confirm whether this file is documentation-only or operational input.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/18_gpasswd_change_member_list-no_gshadow_file/gpasswd.test`

- **Purpose**: Validates that `gpasswd -M root,daemon users` updates `/etc/group` membership correctly even when `/etc/gshadow` does not exist.
- **Important symbols/configuration**:
  - `set -e`: abort on first command failure.
  - Sources shared helpers:
    - `../../../common/config.sh` (environment save/restore + fixture switching),
    - `../../../common/log.sh` (status logging).
  - Lifecycle controls:
    - `save_config`, `change_config`, `restore_config`.
    - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup on exit/failure, later cleared with `trap '' 0` on success path.
  - Core operation: `rm -f /etc/gshadow` then `gpasswd -M root,daemon users`.
  - Assertions via `../../../common/compare_file.pl`:
    - `/etc/passwd` unchanged vs `config/etc/passwd`
    - `/etc/group` matches `data/group`
    - `/etc/shadow` unchanged vs `config/etc/shadow`
    - `/etc/gshadow` remains absent (`test ! -f /etc/gshadow`)
- **Dependencies**:
  - System files under `/etc` (requires privileged test context/chroot/container).
  - `gpasswd` binary behavior from shadow suite.
  - Perl comparator script and common harness scripts.
- **Integration role**:
  - Regression test in shadow’s grouptools `gpasswd` matrix, specifically targeting no-gshadow behavior during member-list replacement.
  - Confirms limited side effects: only group membership should change.
- **Risks / edge cases**:
  - Strong environment coupling: unsafe outside isolated test root (modifies real `/etc/*`).
  - Assumes deterministic account/group baseline from fixtures.
  - Failure trap on `EXIT` is robust, but any restore bug can leak system state.
  - Missing checks for command stderr/warnings; only final filesystem state is asserted.
- **Study notes**:
  - Compare with sibling tests that include `/etc/gshadow` to understand expected fallback paths in `gpasswd`.
  - Inspect expected `data/group` to see exact transformation (replacement semantics vs append/remove behavior).
  - Review whether absence of `/etc/gshadow` should be preserved (current test asserts yes) across shadow versions.

