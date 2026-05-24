# Research: sources/base-system/shadow/tests/usertools/35_usermod-u_invalid_UID/usermod.test

Source group: `group-007446-7e365e0dd4b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/35_usermod-u_invalid_UID/config.txt`

- **Purpose**: Declares test precondition state: user `foo` must exist before running the case.
- **Important symbols/configuration**: Single fixture line: `user foo exists.`.
- **Dependencies**: Consumed by the surrounding shadow test harness that provisions accounts/files from `config.txt`.
- **Integration role**: Provides deterministic setup for `usermod.test`, ensuring UID-change logic is tested on a real existing user.
- **Risks**: If fixture parsing/provisioning differs across environments, test may fail for setup reasons rather than UID-validation behavior.
- **Study notes**: Treat as declarative fixture metadata, not executable logic.

## `sources/base-system/shadow/tests/usertools/35_usermod-u_invalid_UID/usermod.test`

- **Purpose**: Verifies `usermod` rejects an invalid UID value (`100a1`) and leaves account databases unchanged.
- **Important symbols/configuration**:
  - `set -e`: fail-fast behavior for unexpected command errors.
  - `log_start` / `log_status`: structured test logging.
  - `save_config`, `change_config`, `restore_config`: snapshot, mutate, and restore system account files.
  - `trap '... restore_config' 0`: guarantees cleanup on failure path.
  - Expected exit status: `3` (`test "$status" = "3"`).
  - Error output check: `diff -au data/usermod.err tmp/usermod.err`.
  - File integrity checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shared harness scripts: `../../common/config.sh`, `../../common/log.sh`.
  - External tools: `usermod`, `diff`, Perl script `../../common/compare_file.pl`.
  - Golden file: `data/usermod.err`.
- **Integration role**: Negative-path validation in the `shadow` usertools suite; ensures parser/validator correctness and no side effects on critical auth/account files.
- **Risks**:
  - Error-text diff is brittle to message wording/localization changes.
  - Hardcoded status `3` couples test to current exit-code contract.
  - Relies on controlled `/etc/*` test redirection from harness; broken harness isolation could make test unsafe/noisy.
- **Study notes**:
  - This test checks both **functional rejection** and **state immutability**.
  - Pattern is reusable for other invalid-input `usermod` scenarios (capture stderr + assert no file mutations).

