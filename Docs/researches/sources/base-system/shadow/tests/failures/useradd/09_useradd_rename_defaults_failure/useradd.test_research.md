# Research: sources/base-system/shadow/tests/failures/useradd/09_useradd_rename_defaults_failure/useradd.test

Source group: `group-005494-1cb25ae40a01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/useradd/09_useradd_rename_defaults_failure/config.txt`

- **Purpose**: Minimal fixture input declaring an existing group (`foo`, GID `1000`) for this failure-path test scenario.
- **Important symbols/configuration**:
  - `group foo, GID 1000`: likely consumed by the test harness to prebuild `/etc/group`-related state.
- **Dependencies**:
  - Indirectly depends on the shared test framework/parser used by adjacent `shadow` tests (not shown here).
- **Integration role**:
  - Provides baseline account/group data so `useradd -D -g 10` can run in a controlled environment while the write/rename failure is injected.
- **Risks**:
  - Very sparse fixture; if parser expectations change (format, required fields), this line could silently stop applying intended setup.
- **Study notes**:
  - Confirm how `config.txt` is parsed in `../../../common/config.sh` or helper scripts to verify exact semantics of this DSL line.

## FILE: `sources/base-system/shadow/tests/failures/useradd/09_useradd_rename_defaults_failure/useradd.test`

- **Purpose**: Validates that `useradd -D -g 10` fails correctly when writing `/etc/default/useradd` is forced to fail via injected rename failure.
- **Important symbols/configuration**:
  - `set -e`: abort on unexpected command failures.
  - `LD_PRELOAD=../../../common/rename_failure.so` + `FAILURE_PATH=/etc/default/useradd`: fault injection mechanism.
  - Expected exit code: `status == 1`.
  - Error-output normalization: `sed -e 's/nuadd....../nuaddXXXXXX/'` before `diff` against golden file.
  - Final integrity checks: compares `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `config/etc/*`.
- **Dependencies**:
  - `../../../common/config.sh`, `../../../common/log.sh` (test harness utilities).
  - `rename_failure.so` preload shim.
  - `../../../common/compare_file.pl`.
  - Golden expected stderr: `data/useradd.err`.
- **Integration role**:
  - Part of failure regression coverage for `shadow` `useradd` defaults handling, ensuring transactional safety (no unintended system file mutation on failure).
- **Risks**:
  - `log_start` message says “failure to write /etc/gshadow” while injected path is `/etc/default/useradd`; this mismatch can mislead debugging/documentation.
  - Relies on exact stderr text (with only partial normalization), so message wording changes can cause brittle failures.
  - Uses hardcoded relative paths; sensitive to layout changes.
- **Study notes**:
  - Verify whether exit status `1` is contractually stable across `useradd` versions.
  - Review `data/useradd.err` to understand exactly which failure text is considered canonical.
  - Check whether additional nondeterministic tokens beyond `nuadd...` may need normalization for cross-platform stability.

