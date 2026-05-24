# Research: sources/base-system/shadow/tests/usertools/useradd/65_useradd_locked_group/useradd.test

Source group: `group-007953-0ea9d8cb11e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/65_useradd_locked_group/config.txt`

- **Purpose**: Empty test-local config artifact; likely present to satisfy shared test harness layout expectations.
- **Important symbols/configuration**: No content, so no explicit knobs defined in this file.
- **Dependencies**: Implicitly depends on harness behavior from `../../../common/config.sh` (used by companion test) that may read test directory config assets by convention.
- **Integration role**: Acts as a structural placeholder in the test case directory; the actual behavior for this case is implemented in `useradd.test`.
- **Risks**: Because it is empty, any future assumption that this file carries overrides could silently fail unless harness validates required config keys.
- **Study notes**: If documenting or extending this test family, confirm whether empty `config.txt` is intentional convention vs. missing fixture data.

## `sources/base-system/shadow/tests/usertools/useradd/65_useradd_locked_group/useradd.test`

- **Purpose**: Negative test verifying `useradd` fails safely when `/etc/group` is lock-held (`/etc/group.lock` exists), and that no account database files are modified.
- **Important symbols/configuration**:
  - `set -e`: abort on unhandled command errors.
  - `save_config` / `change_config` / `restore_config`: test harness lifecycle for system file fixtures.
  - `trap ... 0`: on script exit, mark failure, restore config, and remove `/etc/group.lock` unless success path clears trap.
  - Expected failure code: `status == 10`.
  - Error output check: `diff -au data/useradd.err tmp/useradd.err`.
  - File integrity checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shell helpers: `../../../common/config.sh`, `../../../common/log.sh`.
  - External tools: `useradd`, `diff`, `touch`, `cat`, `rm`, Perl comparator script.
  - Fixture files not shown here: `data/useradd.err`, `config/etc/*`.
- **Integration role**: One case in Shadow’s `useradd` regression suite, validating lock-handling and non-destructive failure semantics under concurrent/locked group database conditions.
- **Risks**:
  - Hardcoded status `10` may be platform/version sensitive if `useradd` exit code mapping changes.
  - Direct use of `/etc/group.lock` assumes test isolation/privileges and may conflict with parallel test execution on shared hosts.
  - `set -e` plus compound failure capture is correct here, but brittle if surrounding commands are refactored.
- **Study notes**:
  - Core assertion is two-part: correct failure signaling (exit code + stderr text) and zero mutation of account files.
  - Good reference case for adding similar lock-file tests (e.g., passwd/shadow lock scenarios) using the same harness pattern.

