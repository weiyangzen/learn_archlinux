# Research: sources/base-system/shadow/tests/failures/useradd/06_useradd_rename_shadow_failure/useradd.test

Source group: `group-005482-0d8269a8879d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/useradd/06_useradd_rename_shadow_failure/config.txt`

- **Purpose**: Test fixture input defining an existing group `foo` with GID `1000` before the failure scenario runs.
- **Important symbols/config**:  
  - `group foo, GID 1000` (DSL-like fixture line consumed by test setup tooling).
- **Dependencies**: Parsed by the shared test config machinery (`change_config` from common scripts), which materializes `/etc/group` test state.
- **Integration role**: Ensures `useradd foo` runs in a controlled baseline where group resolution is predictable during the `/etc/shadow` write-failure path.
- **Risks**:
  - Fixture grammar is strict; small format drift can silently break setup.
  - Hardcoded GID `1000` can collide with other fixture assumptions if reused broadly.
- **Study notes**: Confirm exact fixture grammar and merge behavior in `tests/common/config.sh` to understand how `config/etc/group` is generated.

---

### FILE: `sources/base-system/shadow/tests/failures/useradd/06_useradd_rename_shadow_failure/useradd.test`

- **Purpose**: Verifies `useradd` behavior when writing `/etc/shadow` fails (simulated rename failure), including exit code, stderr, and filesystem rollback/integrity.
- **Important symbols/configuration**:
  - `set -e`: aborts on unexpected command failures.
  - `trap '... restore_config' 0`: always restore system files and log failure unless explicitly cleared.
  - `LD_PRELOAD=.../rename_failure.so FAILURE_PATH=/etc/shadow useradd foo`: fault injection at rename/write path for shadow file.
  - `status` expected to be `1`.
  - `diff -au data/useradd.err tmp/useradd.err`: asserts exact expected error output.
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against expected fixtures.
- **Dependencies**:
  - Shared harness scripts: `common/config.sh`, `common/log.sh`.
  - Fault injector: `common/rename_failure.so`.
  - Golden files: `data/useradd.err`, `data/passwd`, `config/etc/{group,shadow,gshadow}`.
  - Runtime tools: `useradd`, `diff`, Perl helper script.
- **Integration role**: Negative-path regression test in shadow’s `useradd` failure suite; guards transactional behavior and user-facing diagnostics when shadow update fails.
- **Risks**:
  - Error-message diff is brittle to wording/localization changes.
  - Assumes exit code `1`; upstream behavior changes could fail test despite acceptable semantics.
  - `LD_PRELOAD` may behave differently across libc/toolchain environments.
- **Study notes**:
  - Cross-check neighboring failure tests to map expected rollback guarantees.
  - Inspect `rename_failure.so` implementation to see whether failure is injected on `rename`, `renameat`, or both.

