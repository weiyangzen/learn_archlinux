# Research: sources/base-system/shadow/tests/usertools/40_usermod_-d_invalid_homedir/usermod.test

Source group: `group-007466-b75dfbbf5252`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/40_usermod_-d_invalid_homedir/config.txt`

- **Purpose**: Declares baseline fixture state for this test case: user `foo` must already exist.
- **Important symbols/config**: Single directive-like line: `user foo exists.`
- **Dependencies**: Consumed by the shared test harness (`save_config`/`change_config`) sourced in the `.test` script.
- **Integration role**: Provides deterministic preconditions so `usermod -d ... foo` exercises validation logic, not “missing user” behavior.
- **Risks**: If fixture parsing changes or user creation fails upstream, this test can fail for setup reasons rather than argument-validation reasons.
- **Study notes**: Minimal fixture file; all behavioral assertions live in `usermod.test`.

### FILE: `sources/base-system/shadow/tests/usertools/40_usermod_-d_invalid_homedir/usermod.test`

- **Purpose**: Verifies `usermod` rejects an invalid home directory passed with `-d` (contains a newline), returns expected exit code, emits expected error text, and does not mutate account databases.
- **Important symbols/configuration**:
  - `set -e` for fail-fast behavior.
  - Sources `../../common/config.sh` and `../../common/log.sh`.
  - Lifecycle helpers: `save_config`, `change_config`, `restore_config`.
  - Failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`.
  - Core command under test:
    - `usermod -d 'home\ndirectory' foo 2>tmp/usermod.err`
  - Expected status check: `test "$status" = "3"`.
  - Error output golden check: `diff -au data/usermod.err tmp/usermod.err`.
  - State integrity checks via `../../common/compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Runtime tools: `usermod`, `diff`, `cat`, shell builtins.
  - Test infra scripts/perl helper in `../../common/`.
  - Golden file `data/usermod.err`.
- **Integration role**: Negative-path regression test in Shadow’s usertools suite, ensuring validation and transactional safety (no partial writes on invalid input).
- **Risks**:
  - Exact stderr diff is brittle across wording/formatting/localization changes.
  - Exit-code assertion (`3`) is contract-sensitive; upstream changes in code mapping will fail test.
  - Uses real `/etc/*` paths in test environment; relies on harness isolation to avoid host contamination.
- **Study notes**:
  - Interesting edge case: newline inside shell single-quoted argument intentionally creates structurally invalid home path input.
  - The script captures expected command failure while preserving `set -e` semantics via `&& exit 1 || { status=$?; }`.


