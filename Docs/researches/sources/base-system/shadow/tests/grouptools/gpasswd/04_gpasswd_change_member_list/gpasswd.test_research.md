# Research: sources/base-system/shadow/tests/grouptools/gpasswd/04_gpasswd_change_member_list/gpasswd.test

Source group: `group-005758-96e0f87505b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/04_gpasswd_change_member_list/config.txt`

- **Purpose**: Documents the test fixture assumptions for this case (`gpasswd -M` member-list replacement).
- **Important configuration**:
  - Comments note known credentials for `root` and `myuser` in the fixture.
  - Declares expected starting state: `user foo, in group users`.
- **Dependencies**: Indirectly consumed by the test harness/fixture tooling (not executed directly as code).
- **Integration role**: Serves as human-readable setup context for the companion test script and expected data files.
- **Risks**:
  - Drift between documented setup and actual fixture files (`config/etc/*`, `data/*`) could mislead debugging.
  - Plaintext password hints are acceptable for tests but risky if reused outside isolated test contexts.
- **Study notes**:
  - Treat as scenario metadata: verify it matches actual pre-test account/group state when failures occur.

### `sources/base-system/shadow/tests/grouptools/gpasswd/04_gpasswd_change_member_list/gpasswd.test`

- **Purpose**: Validates that `gpasswd -M foo users` correctly sets group `users` member list to exactly `foo` (1→1 member case).
- **Important symbols/configuration**:
  - `set -e`: aborts on first failing command.
  - Sources shared helpers:
    - `../../../common/config.sh` (config save/restore + mutation helpers).
    - `../../../common/log.sh` (logging helpers).
  - Lifecycle functions: `save_config`, `change_config`, `restore_config`.
  - Logging: `log_start`, `log_status`.
  - Exit trap: `trap 'log_status ... "FAILURE"; restore_config' 0` ensures cleanup on failure.
- **Dependencies**:
  - System/tool dependency: `gpasswd`.
  - Perl comparator: `../../../common/compare_file.pl`.
  - Fixture/expected files:
    - `config/etc/passwd`, `config/etc/shadow`
    - `data/group`, `data/gshadow`
  - Live targets: `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Integration role**:
  - One scenario in the shadow test suite’s `grouptools/gpasswd` coverage.
  - Uses common harness patterns for deterministic state changes and rollback.
  - Confirms command effect plus non-regression on unrelated account DB files.
- **Risks**:
  - Requires privileged/system-level file manipulation; fragile outside controlled test environments.
  - Hard dependency on exact file formatting/content in expected artifacts.
  - Trap is disabled only at end (`trap '' 0`), so mid-script behavior relies on proper helper robustness.
- **Study notes**:
  - Core assertion is split across file comparisons: success means only intended group/gshadow membership state changes.
  - Good reference pattern for other shadow tests: mutate, compare all relevant auth DB files, restore reliably.

