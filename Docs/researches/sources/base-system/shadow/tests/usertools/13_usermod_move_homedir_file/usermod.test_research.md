# Research: sources/base-system/shadow/tests/usertools/13_usermod_move_homedir_file/usermod.test

Source group: `group-007358-22333421f361`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/13_usermod_move_homedir_file/config.txt`

- **Purpose**: Declares test precondition: user `foo` has home `/home/foo`, and this path will be intentionally created as a **regular file** (not directory) by the test harness.
- **Important symbols/config**:
  - User: `foo`
  - Home path under test: `/home/foo`
  - Scenario type: invalid source home type for move (`file` vs `directory`)
- **Dependencies**: Consumed by surrounding shadow test framework (exact parser/loader not shown here).
- **Integration role**: Provides fixture intent for `usermod.test`; keeps scenario description explicit and reproducible.
- **Risks**:
  - Assumes `foo` exists and is configured by shared test setup.
  - If framework interpretation of this text changes, test meaning could drift.
- **Study notes**:
  - This file is documentation-like metadata; behavior is implemented in `usermod.test`.
  - Key edge case: moving home with `-m` should fail when original home is not a directory.

---

### FILE: `sources/base-system/shadow/tests/usertools/13_usermod_move_homedir_file/usermod.test`

- **Purpose**: Regression/behavior test ensuring `usermod -m -d /home/foo2 foo` fails safely when current home `/home/foo` is a regular file.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - Sources shared helpers:
    - `../../common/config.sh`
    - `../../common/log.sh`
  - Lifecycle helpers:
    - `save_config`, `change_config`, `restore_config`
    - `log_start`, `log_status`
  - Cleanup trap:
    - `trap '... restore_config; rm -f /home/foo' 0`
  - Command under test:
    - `usermod -m -d /home/foo2 foo`
  - Expected failure code: `12`
  - Golden-output checks:
    - `diff -au data/usermod.err tmp/usermod.err`
    - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
  - Filesystem assertions:
    - `/home/foo` remains a file
    - `/home/foo2` is not created
- **Dependencies**:
  - System tools: `usermod`, `diff`, `cat`, `touch`, `test`, shell.
  - Project scripts/data: `compare_file.pl`, `data/usermod.err`, baseline config files.
  - Requires privilege/environment capable of editing `/etc/*` and writing `/home/*`.
- **Integration role**:
  - Part of shadow `usertools` test suite validating negative-path safety and no partial account DB mutation on failure.
  - Guards against regressions where `usermod -m` might incorrectly proceed or alter system files when source home is invalid.
- **Risks**:
  - **Environment-coupled**: touches real `/etc` and `/home`; relies on harness isolation.
  - **Error-text brittleness**: exact stderr diff can fail on message wording/localization changes.
  - **Exit-code coupling**: strict `12` expectation may break if upstream codes are refactored.
  - **Trap semantics**: trap on `0` runs on all exits; script neutralizes it only at success end (`trap '' 0`), which is correct but easy to misread.
- **Study notes**:
  - The `&& exit 1 || { status=$?; }` pattern intentionally captures nonzero status while failing if command unexpectedly succeeds.
  - Test verifies both user-visible failure and invariant preservation (account files + filesystem state), which is stronger than checking stderr alone.


