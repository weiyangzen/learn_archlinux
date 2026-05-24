# Research: sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/usedel.test

Source group: `group-005576-b413937ff495`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/config.txt`
- **Purpose**: Minimal fixture input for this test case; declares group `foo` with GID `1000`.
- **Important symbols/configuration**: `group foo, GID 1000` (likely consumed by shared test setup logic).
- **Dependencies**: Indirectly depends on the test framework/parser behind `change_config` (from shared scripts), not shown here.
- **Integration role**: Provides initial identity/group state for the `userdel` failure scenario in the same directory.
- **Risks**: Hardcoded numeric ID can collide if fixture isolation is weak; behavior depends on how strictly the shared parser validates this format.
- **Study notes**: Confirm how `config.txt` is transformed into `/etc/group` content by inspecting `../../../common/config.sh`.

### FILE: `sources/base-system/shadow/tests/failures/userdel/14_userdel_rename_subuid_failure/usedel.test`
- **Purpose**: Regression/failure test ensuring `userdel foo` reports an error when writing `/etc/subuid` fails (simulated via `LD_PRELOAD`).
- **Important symbols/configuration**:
  - `set -e` for fail-fast execution.
  - Shared hooks: `. ../../../common/config.sh`, `. ../../../common/log.sh`.
  - Lifecycle calls: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Failure injection: `LD_PRELOAD=../../../common/rename_failure.so` with `FAILURE_PATH=/etc/subuid`.
  - Expected return code: `16`.
  - Golden stderr check: `diff -au data/userdel.err tmp/userdel.err`.
  - Post-run file checks via `../../../common/compare_file.pl` against `data/*` and `config/etc/*`.
- **Dependencies**:
  - Shell tooling: `diff`, `cat`, `rm`, `test`.
  - Shadow test utilities in `../../../common/`.
  - A writable test environment with `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subuid`, `/etc/subgid` under fixture control.
- **Integration role**: Part of `shadow` failure-path suite for `userdel`; validates both error reporting and resulting file states under forced subuid rename failure.
- **Risks**:
  - Status code assertion (`16`) is strict and may break if upstream exit-code mapping changes.
  - Global `/etc/*` path assumptions require strong sandboxing/isolation.
  - Relies on preload-based fault injection, which can be sensitive to libc/linker/runtime differences.
- **Study notes**:
  - Inspect `data/passwd`, `data/group`, `data/shadow`, `data/gshadow`, `config/etc/subuid`, `config/etc/subgid` to determine intended transactional outcome.
  - Inspect `rename_failure.so` to verify exactly which rename/write path is intercepted.
  - Filename `usedel.test` (vs `userdel.test`) may be intentional legacy naming; worth checking suite discovery rules.

