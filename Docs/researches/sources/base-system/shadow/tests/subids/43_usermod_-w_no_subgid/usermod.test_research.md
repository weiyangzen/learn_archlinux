# Research: sources/base-system/shadow/tests/subids/43_usermod_-w_no_subgid/usermod.test

Source group: `group-007146-de6c1b5b0be1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/43_usermod_-w_no_subgid/config.txt`

- **Purpose**: Placeholder config file for this test case; currently empty.
- **Important symbols/configuration**: None present.
- **Dependencies**: Indirect only; test logic in `usermod.test` relies on shared harness scripts and baseline files, not on content here.
- **Integration role**: Signals this test directory follows the standard layout (`config/`, `data/`, `tmp/`), but contributes no explicit config overrides itself.
- **Risks**: Empty file can be ambiguous (intentional vs missing setup). Future maintainers may assume omitted setup accidentally.
- **Study notes**: Verify whether sibling tests in `tests/subids/` use non-empty `config.txt` to understand when this file is expected to carry per-test metadata.

### `sources/base-system/shadow/tests/subids/43_usermod_-w_no_subgid/usermod.test`

- **Purpose**: Negative test validating `usermod -w` behavior when `/etc/subgid` is absent. It expects failure, specific exit code, specific stderr, and no unintended account DB changes.
- **Important symbols/configuration**:
  - `set -e`: aborts on unexpected command failures.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared test harness functions.
  - `save_config` / `restore_config` / `change_config`: snapshot and prepare test system files.
  - `trap 'log_status ...; restore_config' 0`: cleanup and failure logging on exit unless cleared.
  - Core command under test: `usermod -w 100000-100000 foo`.
  - Expected status: `2`.
  - Error output golden file check: `diff -au data/usermod.err tmp/usermod.err`.
  - Integrity checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subuid`; asserts `/etc/subgid` absent.
- **Dependencies**:
  - Runtime tools: `usermod`, `diff`, `rm`, `cat`, shell.
  - Test harness scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - Fixture files: `data/usermod.err`, `config/etc/*`.
- **Integration role**: Guards regression in shadow’s subid handling: missing `subgid` must cause `usermod -w` failure without mutating unrelated account databases.
- **Risks**:
  - Test depends on exact stderr text (`diff` against golden file), so message wording changes can fail test without behavioral regression.
  - Global `/etc/*` manipulation requires strict harness isolation; leakage would affect neighboring tests.
  - Assumes exit code contract (`2`) is stable.
- **Study notes**:
  - Typo in log title string: `"fails is there is no subgid file"` (non-functional but visible in logs).
  - Compare with nearby `subids` tests for complementary cases (`subgid` present, `-v`/`-w` combinations) to map intended CLI/error-code matrix.

