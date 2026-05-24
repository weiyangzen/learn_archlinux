# Research: sources/base-system/shadow/tests/subids/17_useradd_invalid_subgid_configuration3/useradd.test

Source group: `group-007042-f9178e26e636`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/17_useradd_invalid_subgid_configuration3/config.txt`
- **Purpose**: This file is present but empty in the provided view, so it likely acts as a placeholder or “no extra inline config” marker for this test case.
- **Important symbols/configuration**: None visible (0 content).
- **Dependencies**: Indirect only; the test directory still relies on `config/` fixture files and shared harness scripts.
- **Integration role**: Its existence keeps case structure consistent with neighboring tests that may use `config.txt`.
- **Risks**: Easy to misread as missing data rather than intentional emptiness; behavior depends entirely on other fixtures/scripts.
- **Study notes**: Confirm whether the harness reads `config.txt` conditionally in `../../common/config.sh`.

### `sources/base-system/shadow/tests/subids/17_useradd_invalid_subgid_configuration3/useradd.test`
- **Purpose**: Negative test ensuring `useradd foo` fails when subgid configuration is invalid, returns status `18`, prints the expected error text, and leaves account databases unchanged.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - `log_start`, `log_status`: test lifecycle logging.
  - `save_config`, `change_config`, `restore_config`: fixture/environment setup/teardown.
  - `trap '... restore_config' 0`: guarantees cleanup and failure logging on exit.
  - Expected exit code check: `test "$status" = "18"`.
  - Output assertion: `diff -au data/useradd.err tmp/useradd.err`.
  - State assertions: compares `passwd`, `group`, `shadow`, `gshadow`, `subgid`, `subuid` against fixtures.
- **Dependencies**:
  - Shared harness: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - System command under test: `useradd`.
  - Fixture files under `config/etc/*` and `data/useradd.err`.
- **Integration role**: Part of `shadow` subids test suite; validates error-path safety (no partial writes) for invalid subgid config handling.
- **Risks**:
  - Brittle to exact stderr wording/format (`diff` on full message).
  - Locale/environment differences can break message comparison.
  - Hard-coded status `18` ties test to specific shadow error mapping.
  - Requires writable/isolated test environment for `/etc/*` comparisons.
- **Study notes**:
  - Verify what invalid condition this variant “configuration3” sets in `config/etc/subgid`.
  - Check `data/useradd.err` for exact expected diagnostic and whether it is locale-neutral.
  - Review `common/config.sh` to understand how `/etc` is redirected or sandboxed during test execution.

