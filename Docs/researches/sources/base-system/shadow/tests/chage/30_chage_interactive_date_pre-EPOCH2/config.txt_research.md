# Research: sources/base-system/shadow/tests/chage/30_chage_interactive_date_pre-EPOCH2/config.txt

Source group: `group-004634-99beea632162`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chage/30_chage_interactive_date_pre-EPOCH2/chage.test`

- **Purpose:** End-to-end shell test for interactive `chage` behavior when entering boundary/pre-epoch dates, while asserting system account files remain exactly as expected.
- **Important symbols/config:**
  - `set -e` enforces immediate failure on command errors.
  - Sources shared helpers: `../../common/config.sh` and `../../common/log.sh`.
  - Uses `save_config`, `change_config`, `restore_config` for test sandboxing.
  - `trap 'log_status ... "FAILURE"; restore_config' 0` ensures cleanup/logging on abnormal exit; cleared at end with `trap '' 0`.
  - Executes `./run.exp`, then verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` via `compare_file.pl`.
- **Dependencies:** POSIX shell, `expect` runner output contract, shared test framework scripts, Perl comparator script, and writable test-managed account database files.
- **Integration role:** Orchestrator script for this test case; binds interactive scenario (`run.exp`) to final filesystem-state assertions and standardized logging.
- **Risks/fragility:**
  - Relies on exact golden files and exact environment state.
  - Any prompt/output change in `chage` can fail the flow indirectly through `run.exp`.
  - Trap-on-`EXIT` pattern is robust, but accidental early `restore_config` behavior changes in shared scripts could affect all similar tests.
- **Study notes:** This script validates both behavior and non-regression of account DB contents, not just process exit.

## FILE: `sources/base-system/shadow/tests/chage/30_chage_interactive_date_pre-EPOCH2/config.txt`

- **Purpose:** Minimal fixture declaration for the test environment.
- **Important symbols/config:** `group foo, GID 1000`.
- **Dependencies:** Parsed by the shared config tooling from `../../common/config.sh` (exact parser behavior not shown here).
- **Integration role:** Seeds baseline group state before running interactive `chage` scenario.
- **Risks/fragility:** Sparse fixture means assumptions about users (e.g., `myuser1`) must come from shared/default fixture generation elsewhere.
- **Study notes:** This file alone does not define `myuser1`; that context is external.

## FILE: `sources/base-system/shadow/tests/chage/30_chage_interactive_date_pre-EPOCH2/run.exp`

- **Purpose:** Automates an interactive `chage myuser1` session, feeding specific date/age values and asserting an error path.
- **Important symbols/config:**
  - `set timeout 5` limits each expect wait.
  - `spawn /usr/bin/chage myuser1`.
  - Regex-matched prompts with submitted values:
    - Min age `13`
    - Max age `14`
    - Last change `1970-01-01`
    - Warn `9`
    - Inactive `35`
    - Account expiration `1900-01-01`
  - Expects exact error line: `chage: error changing fields\r\n`.
  - EOF check distinguishes normal termination from hanging/unexpected output.
- **Dependencies:** `expect` interpreter, exact `chage` prompt text/format, account fixture containing `myuser1`.
- **Integration role:** Core behavioral stimulus for this case; `chage.test` wraps it and validates resulting files.
- **Risks/fragility:**
  - Highly sensitive to localization and prompt wording.
  - Timeout of 5s may be flaky on slow systems.
  - Regex escaping comments indicate known brittleness around bracket handling.
- **Study notes:** Test intent appears to probe pre-epoch handling (`1900-01-01`) while still accepting epoch boundary input (`1970-01-01`) in the same interaction, expecting overall field-change failure.

