# Research: sources/base-system/shadow/tests/usertools/46_usermod-l_existing_username_shadow/usermod.test

Source group: `group-007490-f643ee43d530`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/46_usermod-l_existing_username_shadow/config.txt`

- **Purpose**: Declares the precondition for the test scenario: two existing users (`foo`, `foo2`) with distinct UIDs (`1000`, `1001`), so renaming `foo` to `foo2` should conflict.
- **Important symbols/configuration**:
  - `user foo exists, UID 1000`
  - `user foo2 exists, UID 1001`
- **Dependencies**: Consumed by the test harness/config mutation helpers (`save_config`, `change_config`, `restore_config`) sourced in the shell test.
- **Integration role**: Provides deterministic account-state setup for the `usermod -l` collision test in the same directory.
- **Risks**:
  - If fixture parsing changes in `common` scripts, this text format could silently stop applying expected users.
  - UID assumptions may collide with host/container defaults if isolation is weak.
- **Study notes**:
  - Verify how `change_config` maps this human-readable format into `/etc/{passwd,group,shadow,gshadow}` fixtures.
  - Confirm whether UID values are semantically required or just contextual metadata for readability.

### FILE: `sources/base-system/shadow/tests/usertools/46_usermod-l_existing_username_shadow/usermod.test`

- **Purpose**: Negative test for `usermod -l`: ensures renaming `foo` to already-existing username `foo2` fails correctly and does not mutate account databases.
- **Important symbols/configuration**:
  - `set -e`: abort on unhandled command failures.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: default exit path marks failure + restores state.
  - `usermod -l foo2 foo 2>tmp/usermod.err && exit 1 || { status=$?; }`: asserts command must fail; captures exit code.
  - `test "$status" = "9"`: expected failure code is `9`.
  - `diff -au data/usermod.err tmp/usermod.err`: validates exact stderr text.
  - `../../common/compare_file.pl ...`: asserts `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged vs fixtures.
  - Success path resets trap (`trap '' 0`) after explicit `restore_config`.
- **Dependencies**:
  - Shell helpers: `../../common/config.sh`, `../../common/log.sh`
  - Fixture files under `config/etc/*` and expected stderr `data/usermod.err`
  - Perl comparator `../../common/compare_file.pl`
  - System tool under test: `usermod`
- **Integration role**: Part of shadow’s `usertools` regression suite, specifically guarding username-collision behavior and side-effect safety across all relevant account files.
- **Risks**:
  - Brittle stderr matching (`diff`) can fail on minor wording/localization changes.
  - Hardcoded status `9` couples test to current error-code contract.
  - Uses real `/etc/*` paths in test logic, so isolation/sandbox correctness is critical.
- **Study notes**:
  - Locate where exit code `9` is defined in shadow sources/docs to confirm contract stability.
  - Check whether suite enforces locale (e.g., `LC_ALL=C`) to stabilize error-message assertions.
  - Review sibling `usermod` tests for consistent trap/error-handling pattern and potential refactoring opportunities.

