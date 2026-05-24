# Research: sources/base-system/shadow/tests/failures/usermod/13_usermod_-v_open_subuid_failure/usermod.test

Source group: `group-005632-05fdad70e7b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/usermod/13_usermod_-v_open_subuid_failure/config.txt`
- **Purpose**: Seed test account/group state with a single group entry for `foo` (`GID 1000`) before running the failure-path test.
- **Important symbols/config**:  
  - `group foo, GID 1000` (minimal fixture declaration).
- **Dependencies**: Consumed by the test harness helpers (`save_config` / `change_config`) to materialize `/etc/*` test files.
- **Integration role**: Provides deterministic baseline state so `usermod -v ... foo` can run against known identity data.
- **Risks**: Very minimal fixture; if the harness expects additional user/group context elsewhere, this file alone is insufficient.
- **Study notes**: Verify how this declarative line is translated into concrete `config/etc/group` and related files by common test tooling.

### `sources/base-system/shadow/tests/failures/usermod/13_usermod_-v_open_subuid_failure/usermod.test`
- **Purpose**: Validate `usermod` behavior when opening `/etc/subuid` fails during `-v` (subuid range add), ensuring proper error reporting, exit code, and no side effects.
- **Important symbols/configuration**:
  - `set -e`: abort on unexpected command failures.
  - `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared harness setup/logging.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup + failure status on exit unless cleared.
  - Fault injection:  
    `LD_PRELOAD=../../../common/open_RDWR_failure.so FAILURE_PATH=/etc/subuid usermod -v 100000-100000 foo`
  - Expected exit status: `16`.
  - Error output assertion: `diff -au data/usermod.err tmp/usermod.err`.
  - Postcondition checks: `compare_file.pl` verifies no changes in `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.
- **Dependencies**:
  - Shared test harness scripts (`config.sh`, `log.sh`).
  - Preload shim `open_RDWR_failure.so` with `FAILURE_PATH` contract.
  - Fixture snapshots under `config/etc/*` and expected stderr file `data/usermod.err`.
  - Perl helper `../../../common/compare_file.pl`.
- **Integration role**: Regression test in `failures/usermod` suite for subordinate-ID file access errors; enforces transactional safety (no file mutations on failure).
- **Risks**:
  - Hard-coded numeric status (`16`) can break if error mapping changes.
  - Exact stderr diff can be brittle across message wording or localization.
  - Relies on `LD_PRELOAD`; may be sensitive to platform/linker/security settings.
- **Study notes**:
  - Cross-check neighboring `usermod` failure tests for shared exit-code conventions.
  - Confirm whether stderr expectations are locale-pinned in harness.
  - Inspect `open_RDWR_failure.so` behavior to ensure it targets open mode/path exactly as intended.

