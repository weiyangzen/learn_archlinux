# Research: sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/useradd.test

Source group: `group-007238-82227d6b21ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/config.txt`

- **Purpose**: No content is present; this file currently contributes no explicit test-local configuration.
- **Important symbols/configuration**: None defined in-file (empty).
- **Dependencies**: Indirect only, if the harness expects this path to exist.
- **Integration role**: Acts as a placeholder/config hook for this test case directory; effective behavior comes from shared scripts instead.
- **Risks**:  
  - Silent reliance on defaults from shared config can make test behavior less obvious.  
  - Future maintainers may assume this file is meaningful when it is not.
- **Study notes**: Verify whether `../../common/config.sh` reads per-test `config.txt`; if yes, document that this test intentionally uses defaults.

## FILE: `sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/useradd.test`

- **Purpose**: End-to-end regression test for subordinate ID range sorting behavior when adding user `foo`.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - Shared harness imports: `../../common/config.sh`, `../../common/log.sh`.
  - Lifecycle functions: `log_start`, `save_config`, `change_config`, `restore_config`, `log_status`.
  - Failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup/logging on abnormal exit.
  - Assertions:
    - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
    - `diff -au` checks `/etc/subgid`, `/etc/subuid`.
- **Dependencies**:
  - System tools: `useradd`, `diff`, POSIX `sh`.
  - Test fixtures under `data/` (`passwd`, `group`, `shadow`, `gshadow`, `subgid`, `subuid`).
  - Perl comparator script `../../common/compare_file.pl`.
- **Integration role**: Validates that `useradd` plus shadow/subid handling produces exact expected account and subordinate-ID files under test-managed configuration.
- **Risks**:
  - Requires controlled privileges/environment (writes to `/etc/*`); unsafe outside isolated test context.
  - Exact-file comparisons are brittle to distro/tooling format differences.
  - Fixed username `foo` may collide if setup/cleanup is incomplete.
- **Study notes**:
  - `change_config` likely installs fixture configs before mutation; inspect common harness for isolation mechanics.
  - The key signal for this case is ordering/content of `/etc/subuid` and `/etc/subgid` after `useradd foo`.

