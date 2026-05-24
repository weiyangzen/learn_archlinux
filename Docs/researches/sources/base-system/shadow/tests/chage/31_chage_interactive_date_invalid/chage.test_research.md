# Research: sources/base-system/shadow/tests/chage/31_chage_interactive_date_invalid/chage.test

Source group: `group-004636-e601ea77acab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chage/31_chage_interactive_date_invalid/chage.test`

- **Purpose**
  - Shell harness for a Shadow `chage` regression/integration test: run an interactive invalid-date scenario and verify system account files remain exactly as expected.

- **Important symbols/configuration**
  - `set -e`: aborts on first failing command.
  - `cd $(dirname $0)`: forces relative paths to work from test directory.
  - Sources `../../common/config.sh` and `../../common/log.sh`.
  - `save_config` / `change_config` / `restore_config`: lifecycle around temporary `/etc` test state.
  - `trap ... 0`: on exit, logs failure, restores config, removes stale lock files (`/etc/passwd.lock`, `/etc/shadow.lock`).
  - Runs `./run.exp` (Expect script).
  - Validates `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` with `../../common/compare_file.pl` against `config/etc/*`.
  - Final success path: `log_status ... "SUCCESS"`, restore, clear trap.

- **Dependencies**
  - POSIX shell, Expect script, Perl compare utility, shared test helpers in `tests/common`.
  - Write access to `/etc/*` in test environment (or namespaced/chrooted equivalent).

- **Integration role**
  - Acts as the executable test entrypoint in the Shadow test suite for this case.
  - Couples interactive CLI behavior (`run.exp`) with filesystem-level invariant checks (no unintended account DB mutations).

- **Risks**
  - Test metadata string in `log_start` says “creates a shadow entry if there were none”, which appears mismatched to this invalid-date scenario; can confuse triage.
  - Hard dependency on `/etc` paths and lockfile cleanup behavior; fragile outside controlled test harness.
  - `set -e` can hide which exact comparison failed unless logs are inspected carefully.

- **Study notes**
  - This test is more than CLI-output validation: it asserts full post-run integrity of account files.
  - Cleanup of lock files indicates historical concern about interrupted account database edits.

---

## FILE: `sources/base-system/shadow/tests/chage/31_chage_interactive_date_invalid/config.txt`

- **Purpose**
  - Minimal declarative fixture input for test environment setup.

- **Important symbols/configuration**
  - `group foo, GID 1000`: defines one group entry expected/required by fixture generation logic.

- **Dependencies**
  - Parsed by the common test configuration tooling (from `../../common/config.sh` flow).

- **Integration role**
  - Supplies baseline identity database content used before running `chage.test`.

- **Risks**
  - Extremely sparse fixture; hidden assumptions likely come from shared defaults in common setup scripts.
  - If parser format changes, this terse line may fail silently or be misinterpreted.

- **Study notes**
  - Keep in mind this file alone does not describe full passwd/shadow state; it is one input to a larger fixture pipeline.

---

## FILE: `sources/base-system/shadow/tests/chage/31_chage_interactive_date_invalid/run.exp`

- **Purpose**
  - Automates an interactive `chage myuser1` session and injects an invalid date to verify error handling.

- **Important symbols/configuration**
  - `#!/usr/bin/expect`, `set timeout 5`.
  - `spawn /usr/bin/chage myuser1`.
  - Sequential prompts handled with `expect -re`:
    - minimum age -> sends `13`
    - maximum age -> sends `14`
    - last password change -> sends invalid `2000-13-42`
  - Expects exact error line: `chage: error changing fields\r\n`.
  - EOF check ensures process terminates after error; otherwise exits failure.
  - Emits `PASS`/`FAIL` for harness readability.

- **Dependencies**
  - Expect runtime, `/usr/bin/chage`, prompt text format matching current `chage` interactive UI.

- **Integration role**
  - Behavioral core of this test case; `chage.test` wraps it and verifies no file corruption afterward.

- **Risks**
  - Prompt regexes are brittle across localization, wording changes, or formatting tweaks in `chage`.
  - Very short timeout (`5s`) may cause flaky failures on slow CI.
  - Inline comment notes escaping limitations for `[` in regex patterns, hinting maintainability pain in prompt matching.

- **Study notes**
  - Good example of two-layer verification strategy: immediate CLI error + persisted state checks in outer script.
  - Invalid date chosen tests semantic date validation, not just syntactic numeric input.

