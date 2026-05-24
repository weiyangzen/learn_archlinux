# Research: sources/base-system/shadow/tests/cktools/pwck/06_pwck_missing_field_passwd_no_changes/config.txt

Source group: `group-004954-6bc8be0c4c7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — test fixture directives

- **Purpose**: Defines minimal account/group fixture inputs for this test case, specifically introducing a malformed group-related entry (`group foo with typo in group`) while also declaring `user foo`.
- **Important symbols/configuration**:
  - `user foo`
  - `group foo with typo in group` (explicitly indicates intentional typo/malformed group data)
- **Dependencies**: Consumed indirectly by the shared test harness (`change_config` flow in `pwck.test`) that prepares `/etc/*` test data.
- **Integration role**: Drives the scenario “missing/invalid passwd field + no-change path” by setting up inconsistent account database state before `pwck` is executed.
- **Risks**:
  - Fixture grammar is implicit; meaning depends on external parser logic not shown here.
  - Tiny fixture files are brittle if harness parsing rules change.
- **Study notes**: To fully understand impact, inspect common fixture parsing in `tests/common/config.sh` and related `config/etc/*` generated/expected files.

## `pwck.exp` — interactive `pwck` behavior check

- **Purpose**: Automates an interactive `pwck` session and verifies that declining proposed deletions leads to **no file modifications** and exit status `2`.
- **Important symbols/configuration**:
  - `set timeout 2`: short interaction timeout.
  - `expect_after default { ... FAIL ... }`: fail-fast on unexpected output.
  - Root prompt setup in spawned shell, then `pwck`.
  - Expected prompts/messages:
    - `invalid password file entry`
    - deletion prompt for malformed passwd line (`foo:x:1000:1000::`)
    - `no matching password file entry in /etc/passwd`
    - deletion prompt for shadow line (`foo:!:12977:0:99999:7:::`)
    - `pwck: no changes`
  - Verifies `$? == 2`.
- **Dependencies**:
  - `expect` runtime.
  - `pwck` tool behavior/output strings (from shadow suite).
  - Shell prompt assumptions (`# ` expected).
- **Integration role**: Core behavioral oracle for this case; it validates interactive decision handling (“no” twice) and return code semantics.
- **Risks**:
  - Fragile to localization or wording changes in `pwck` output.
  - Fragile prompt expectation (`# `) if shell environment differs.
  - Tight timeout may intermittently fail on slow environments.
- **Study notes**: If failures occur, first check message drift and locale settings; then inspect whether exit code `2` remains the intended contract for detected inconsistencies with no applied changes.

## `pwck.test` — harness wrapper and post-condition verification

- **Purpose**: Orchestrates the full test lifecycle: setup, run `pwck.exp`, and assert all account database files are unchanged.
- **Important symbols/configuration**:
  - `set -e`: abort on command failure.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle:
    - `save_config`
    - `trap ... restore_config` on exit/failure
    - `change_config`
    - run `./pwck.exp`
    - compare expected vs live files via `../../../common/compare_file.pl` for:
      - `/etc/passwd`
      - `/etc/group`
      - `/etc/shadow`
      - `/etc/gshadow`
    - success logging + cleanup.
- **Dependencies**:
  - Common test framework scripts (`config.sh`, `log.sh`).
  - `compare_file.pl`.
  - Fixture tree `config/etc/*`.
  - The expect script in same directory.
- **Integration role**: Bridges fixture injection and interaction test, then enforces repository-level invariant for this case: **`pwck` must not alter system DB files when user declines fixes**.
- **Risks**:
  - Assumes deterministic file state and exact file comparison.
  - Depends on robust cleanup; trap correctness is critical to avoid contaminating subsequent tests.
- **Study notes**: This file encodes the test’s strongest contract (no changes across all four DB files), complementing `pwck.exp`’s message/exit-code checks.

