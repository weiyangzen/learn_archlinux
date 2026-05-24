# Research: sources/base-system/shadow/tests/chsh/03_chsh_usage_invalid_option/config.txt

Source group: `group-004787-a74f732f34b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chsh/03_chsh_usage_invalid_option/chsh.test`

- **Purpose**: Verifies `chsh` behavior for an invalid CLI option (`-Z`): expected exit status `2`, expected usage text, and no mutation of account database files.
- **Important symbols/configuration**:
  - `set -e` for fail-fast behavior.
  - `log_start`, `log_status` from `../../common/log.sh`.
  - `save_config`, `change_config`, `restore_config` from `../../common/config.sh`.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup + failure logging on early exit.
  - Captures stderr to `tmp/usage.out`; compares against golden file `data/usage.out` with `diff -au`.
- **Dependencies**:
  - Shell helpers: `../../common/config.sh`, `../../common/log.sh`.
  - Perl comparator: `../../common/compare_file.pl`.
  - Fixture files under `config/etc/*` and `data/usage.out`.
  - Runtime tools: `chsh`, `diff`, `cat`, POSIX `test`.
- **Integration role**:
  - Negative-path regression test in the `chsh` test suite.
  - Asserts command-line UX contract and state immutability across `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Risks / brittleness**:
  - Exact `diff` against usage text is fragile to formatting/version/localization changes.
  - Hardcoded expected status `2` assumes stable exit-code contract.
  - Assumes `tmp/` exists and environment hooks correctly virtualize `/etc/*`.
  - Typo in log description (“is case”) is cosmetic but can affect report polish/searchability.
- **Study notes**:
  - Pattern used for expected command failure under `set -e`: `cmd && exit 1 || { status=$?; }`.
  - Cleanup logic is explicit at end (`restore_config`; `trap '' 0`) to avoid false failure logging after success.

## `sources/base-system/shadow/tests/chsh/03_chsh_usage_invalid_option/config.txt`

- **Purpose**: Work-item-local config placeholder; currently empty.
- **Important symbols/configuration**: None present.
- **Dependencies**: None explicit in this file.
- **Integration role**: Indicates this test case does not require additional per-case config overrides beyond shared harness behavior.
- **Risks**:
  - Empty file can hide implicit assumptions; readers may expect documented overrides.
- **Study notes**:
  - Confirm whether empty `config.txt` is conventionally required by the harness or simply optional scaffolding.

