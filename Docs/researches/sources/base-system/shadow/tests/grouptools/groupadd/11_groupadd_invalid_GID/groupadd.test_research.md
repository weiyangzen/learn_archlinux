# Research: sources/base-system/shadow/tests/grouptools/groupadd/11_groupadd_invalid_GID/groupadd.test

Source group: `group-006050-049fbb20f3ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt` — test fixture scenario for `11_groupadd_invalid_GID`
- **Purpose**: Documents the account/group topology expected in this test fixture before `groupadd` runs.
- **Important symbols / configuration**:
  - Password comments indicate known credentials for fixture users (`root`, `myuser`) but “no testsuite password”.
  - User `foo` has intentionally mixed membership/admin states across `group` vs `gshadow` (including entries present in only one file).
- **Dependencies**:
  - Relies on paired fixture files under `config/etc/*` being consistent with this narrative.
  - Consumed indirectly by harness helpers (`save_config`, `change_config`, `restore_config`) used in the test script.
- **Integration role**:
  - Establishes a non-trivial baseline so the test can detect accidental modifications to account databases after a failed `groupadd`.
- **Risks**:
  - Drift between this documentation and actual fixture files can mislead debugging.
  - Asymmetric group/gshadow states are intentional; maintainers may “fix” them and invalidate coverage.
- **Study notes**:
  - Treat this as fixture intent documentation, not executable logic.
  - The asymmetric membership/admin entries are likely there to verify full-file immutability checks.

### `groupadd.test` — invalid non-numeric GID behavior test
- **Purpose**: Verifies `groupadd -g 1002a foo` is rejected as invalid numeric GID, with correct exit code, error output, and no side effects on auth/group files.
- **Important symbols / configuration**:
  - `set -e`: fail-fast shell behavior.
  - `log_start`, `log_status`: test lifecycle logging.
  - `save_config` / `change_config` / `restore_config`: fixture setup/teardown from `../../../common/config.sh`.
  - `trap '...FAILURE...restore_config' 0`: ensures cleanup and failure logging unless explicitly cleared.
  - Expected status check: `test "$status" = "3"`.
  - Golden stderr comparison: `diff -au data/groupadd.err tmp/groupadd.err`.
  - Database integrity checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Common harness scripts: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
  - Golden artifact: `data/groupadd.err`.
  - Writable `tmp/` for stderr capture.
  - System `groupadd` behavior and exit-code contract.
- **Integration role**:
  - Negative-path regression test in `grouptools/groupadd` suite, validating input parsing and transactional safety (no file mutation on invalid GID).
- **Risks**:
  - Exit code (`3`) and exact stderr text are implementation/version sensitive; can cause brittle failures across distros/locales.
  - Running against real `/etc/*` is hazardous without strict test isolation/chroot/container guarantees.
- **Study notes**:
  - The command pattern `groupadd ... && exit 1 || { status=$?; }` intentionally flips success into failure and captures expected non-zero status.
  - Final `trap '' 0` disables failure trap only after explicit success path and restore.

