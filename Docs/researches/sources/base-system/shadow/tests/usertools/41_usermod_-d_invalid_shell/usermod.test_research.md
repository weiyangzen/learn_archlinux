# Research: sources/base-system/shadow/tests/usertools/41_usermod_-d_invalid_shell/usermod.test

Source group: `group-007470-ea39c7db59b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/41_usermod_-d_invalid_shell/config.txt`

- **Purpose**: Declares precondition for the test fixture: user `foo` must exist.
- **Important symbols/configuration**: Single line `user foo exists.` drives account setup via shared test harness (not shown here).
- **Dependencies**: Consumed by the surrounding shadow test framework utilities that materialize `/etc/{passwd,group,shadow,gshadow}` test state.
- **Integration role**: Provides baseline identity data so `usermod ... foo` can execute deterministically.
- **Risks**: Minimal local risk, but fragile if harness parsing rules change or if `foo` creation fails upstream.
- **Study notes**: This file is declarative only; behavior is defined almost entirely by common harness scripts.

### FILE: `sources/base-system/shadow/tests/usertools/41_usermod_-d_invalid_shell/usermod.test`

- **Purpose**: Verifies `usermod` rejects an invalid login shell (`-s 'sh:ell'`) and does not mutate account databases.
- **Important symbols/configuration**:
  - `set -e`: fail-fast script behavior.
  - `log_start`, `log_status`: structured test logging.
  - `save_config` / `change_config` / `restore_config`: sandbox and rollback account files.
  - `trap ... 0`: marks failure unless explicitly cleared at end.
  - Expected exit status: `3`.
  - Expected stderr: `data/usermod.err` compared with `tmp/usermod.err`.
  - Integrity checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shared harness files: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - System command under test: `usermod`.
  - Fixture user: `foo` from config.
- **Integration role**: Negative-path regression test in shadow’s usertools suite; confirms argument validation and no side effects on critical auth/account files.
- **Risks**:
  - Error-message diff can be brittle across localization or wording changes.
  - Hard-coded expected status `3` ties test to implementation-specific exit-code contract.
  - Directory name includes `-d_invalid_shell`, but test validates `-s`; naming mismatch may confuse maintenance/reporting.
- **Study notes**:
  - Script intentionally captures failing command exit code via `&& exit 1 || { status=$?; }`.
  - Strong invariant: failed validation must leave all account DB files byte-equivalent to baseline.

