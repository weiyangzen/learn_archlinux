# Research: sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/useradd.test

Source group: `group-007234-fb263f7fcf21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/config.txt`
- **Purpose**: Placeholder config file for this test case directory; content is currently empty.
- **Important symbols/configuration**: None defined in-file.
- **Dependencies**: Likely read indirectly by shared test harness (`save_config`/`change_config`) if that harness scans per-test config files, but this file itself contributes no explicit settings.
- **Integration role**: Acts as a structural artifact in the test fixture layout; may signal “use defaults” for this scenario.
- **Risks**:
  - Empty file can be ambiguous: intentional default vs. missing configuration.
  - Future maintainers may assume it is unused and remove it, potentially breaking harness expectations.
- **Study notes**:
  - Verify in `../../common/config.sh` whether empty `config.txt` has semantic meaning.
  - Check sibling `subids` tests to compare patterns (empty vs populated `config.txt`).

### FILE: `sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/useradd.test`
- **Purpose**: End-to-end shell test validating `useradd foo` behavior when subid ranges are pre-occupied before the minimum expected region (“fill gap” scenario per test name/log message).
- **Important symbols/configuration**:
  - `set -e`: abort on first command failure.
  - `log_start`, `log_status`: standardized test logging hooks.
  - `save_config`, `change_config`, `restore_config`: shared harness functions controlling fixture setup/teardown.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup and failure log on any non-successful exit path.
- **Dependencies**:
  - Shell includes: `../../common/config.sh`, `../../common/log.sh`.
  - External commands: `useradd`, `diff`.
  - Validation helper: `../../common/compare_file.pl`.
  - Fixture files under `data/`: expected `passwd`, `group`, `shadow`, `gshadow`, `subgid`, `subuid`.
  - Writes/reads system files: `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.
- **Integration role**:
  - Part of Shadow’s subid regression suite, confirming user creation updates both account DB files and subordinate ID allocation files.
  - Ensures allocator behavior is deterministic for this pre-seeded edge case by exact file comparisons.
- **Risks**:
  - High environment sensitivity: requires isolated test root/chroot/container so `/etc/*` modifications are safe.
  - Brittle full-file comparisons can fail on unrelated formatting/order differences.
  - `set -e` + broad trap can hide which specific assertion failed unless logs capture command context.
  - Assumes `useradd foo` is idempotently valid in fixture state (no existing `foo`).
- **Study notes**:
  - Inspect `data/subuid` and `data/subgid` to infer exact gap-filling policy expected.
  - Review `common/config.sh` to understand how test fixtures seed `/etc/sub[ug]id` “occupied before min” condition.
  - Compare with nearby `65_useradd_fill_gap*` cases to map allocator edge-case coverage boundaries.

