# Research: sources/base-system/shadow/tests/subids/26_usermod_add_overlapping_ranges/usermod.test

Source group: `group-007078-e03f747627b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/26_usermod_add_overlapping_ranges/config.txt`

- **Purpose**: Defines the fixture identity/group state for user `foo` used by this test case, including intentionally inconsistent group membership/admin entries across `/etc/group` and `/etc/gshadow`.
- **Important symbols/configuration**:
  - `foo` is in `users` **only** in `/etc/group`.
  - `foo` is in `tty` **only** in `/etc/gshadow`.
  - `foo` is member of `floppy`.
  - `foo` is admin of `disk`.
  - `foo` is both admin/member of `fax`.
  - `foo` is admin/member of `cdrom` **only** in `/etc/gshadow`.
- **Dependencies**: Consumed by test harness setup (`change_config` from shared scripts) to materialize baseline `/etc/*` files before running `usermod`.
- **Integration role**: Ensures the subid-overlap test runs against nontrivial account/group metadata, verifying `usermod -v/-w` changes do not corrupt unrelated account/group files.
- **Risks/edge cases**:
  - Asymmetric `/etc/group` vs `/etc/gshadow` state can hide or expose parser/merge bugs.
  - Test correctness depends on deterministic fixture application; stale system state would invalidate assertions.
- **Study notes**:
  - This file describes fixture intent in human-readable form; canonical expected outputs are in `config/etc/*` and `data/*`.
  - Useful for understanding why the test compares all passwd/group/shadow/gshadow files even though operation targets subids.

## `sources/base-system/shadow/tests/subids/26_usermod_add_overlapping_ranges/usermod.test`

- **Purpose**: End-to-end regression test asserting `usermod` accepts adding `subuid`/`subgid` ranges that overlap existing ranges.
- **Important symbols/configuration**:
  - `set -e`: aborts on first failing command.
  - Shared harness: `../../common/config.sh`, `../../common/log.sh`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`.
  - Command under test:  
    `usermod -v 110000-120500 -w 100000-150501 -v 200000-200500 foo`
    - `-v` likely adds subuid ranges (twice, including overlap scenario).
    - `-w` likely adds subgid range.
  - Verification: `../../common/compare_file.pl` against expected `config/etc/*`, `data/subuid`, `data/subgid`.
- **Dependencies**:
  - Shadow test framework scripts/perl comparator.
  - System tools/files: `usermod`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subuid`, `/etc/subgid`.
  - Expected fixture files under `config/` and `data/`.
- **Integration role**:
  - Part of `tests/subids` validating subordinate ID behavior.
  - Confirms both functional result (subid files updated as expected) and non-regression on core account/group databases.
- **Risks/edge cases**:
  - Test runs against real `/etc/*`; safety relies on proper save/restore.
  - Overlap semantics are validated indirectly via full-file comparison; small format/order changes may fail test even if semantically equivalent.
  - Any mismatch in harness cleanup can leave host state altered.
- **Study notes**:
  - Strong “golden file” style test: easiest way to understand expected behavior is inspect `data/subuid` and `data/subgid`.
  - The repeated `-v` argument indicates CLI supports multiple range additions in one invocation.

