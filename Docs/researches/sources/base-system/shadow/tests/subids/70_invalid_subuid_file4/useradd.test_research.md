# Research: sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/useradd.test

Source group: `group-007254-e60555d4c84f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/config.txt`
- **Purpose**: Placeholder test-local config file for this test case; currently empty.
- **Important symbols/configuration**: None defined in-file.
- **Dependencies**: Indirectly depends on the shared test harness behavior (`save_config`, `change_config`, `restore_config`) in case empty config files are still consumed by helpers.
- **Integration role**: Marks this case as a distinct scenario directory (`70_invalid_subuid_file4`) within `shadow` subids tests, even though overrides are not specified here.
- **Risks**:
  - Empty file can hide intent; expected invalid-line fixtures must come from other test assets/harness logic.
  - If harness expects non-empty directives, silent no-op behavior could make the test rely on global defaults.
- **Study notes**:
  - Verify where invalid `/etc/subuid` content is injected (likely `data/` fixtures or `change_config` behavior).
  - Confirm whether `config.txt` is parsed at all for this case.

## `sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/useradd.test`
- **Purpose**: Regression/integration test ensuring `useradd` succeeds and ignores invalid `/etc/subuid` lines with invalid numeric values.
- **Important symbols/configuration**:
  - `set -e`: fail-fast on command errors.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports harness functions.
  - `log_start`, `log_status`: lifecycle logging.
  - `save_config` / `change_config` / `restore_config`: environment setup/teardown.
  - `trap '...restore_config' 0`: guarantees cleanup and failure logging on exit until cleared.
- **Dependencies**:
  - System tools: `useradd`, `diff`, shell.
  - Harness utilities: `../../common/compare_file.pl`.
  - Expected fixtures: `data/passwd`, `data/group`, `data/shadow`, `data/gshadow`, `data/subgid`, `data/subuid`.
- **Integration role**:
  - Validates end-to-end side effects of `useradd foo` across account DB files and subordinate ID files.
  - Fits the `subids` suite by checking parsing robustness for malformed subuid input while preserving expected file outputs.
- **Risks**:
  - Requires privileged/system-like test environment; direct writes to `/etc/*` are high impact.
  - Strict full-file comparisons are brittle if baseline defaults differ by distro/build options.
  - Test description references invalid `/etc/subuid`, but also validates `/etc/subgid`; fixture drift could mask root cause.
- **Study notes**:
  - Confirm fixture contents in `data/subuid` include malformed numeric fields and expected retained/ignored lines.
  - Inspect `change_config` to see how `/etc/subuid` is staged.
  - Check whether `useradd` stderr/warnings are intentionally ignored (test only asserts final file state).

