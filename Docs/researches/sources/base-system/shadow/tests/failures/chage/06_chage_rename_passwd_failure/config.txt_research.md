# Research: sources/base-system/shadow/tests/failures/chage/06_chage_rename_passwd_failure/config.txt

Source group: `group-005187-e7f6c99da126`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/chage/06_chage_rename_passwd_failure/chage.test`

### Purpose
Validates that `chage` correctly handles a simulated failure while updating `/etc/passwd` (rename/write path), returns the expected non-zero status, emits the expected error text, and avoids unintended file corruption.

### Important symbols / configuration
- `set -e`: fail fast on unexpected command errors.
- `trap '...; restore_config; chmod g+s /usr/bin/chage' 0`: always restore test state and `chage` setgid bit on exit.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: imports shared test harness helpers.
- `save_config` / `change_config` / `restore_config`: snapshot, apply fixture, and rollback system account files.
- `chmod g-s /usr/bin/chage` before invocation, then `chmod g+s` after:
  - key for testability: setgid binaries typically block `LD_PRELOAD`, so test removes setgid to allow fault injection.
- Fault injection call:
  - `LD_PRELOAD=.../rename_failure.so FAILURE_PATH=/etc/passwd chage -I 12 bin`
  - simulates rename failure when `/etc/passwd` is targeted.
- Exit-code capture idiom:
  - `... && exit 1 || { status=$?; }` ensures success path is treated as test failure; expected path is command failure with captured status.
- Golden-output and integrity checks:
  - `diff -au data/chage.err tmp/chage.err`
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixtures.

### Dependencies
- Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`
- Fault shim: `../../../common/rename_failure.so`
- File comparer: `../../../common/compare_file.pl`
- Expected artifacts: `data/chage.err`, `data/shadow`, `config/etc/*`
- System binary under test: `/usr/bin/chage`

### Integration role
Part of the `shadow` failure-suite for `chage`; specifically targets passwd-file rename/write failure behavior and regression-protects error reporting + state consistency.

### Risks / fragility
- Directly mutates `/usr/bin/chage` mode; interrupted runs could leave wrong permissions if cleanup fails outside shell trap scope.
- Depends on `LD_PRELOAD` behavior and platform loader semantics.
- Assumes specific exit code (`1`) and exact stderr text; can be brittle across upstream wording/errno-mapping changes.
- Requires test environment where account DB files are safely sandboxed or controlled by harness.

### Study notes
- This test is mainly a transactional-integrity check under injected syscall-layer failure.
- The setgid toggle is central to understanding why preload-based fault injection works here.
- Compare alongside sibling `chage` failure tests to map coverage of other write/lock/update failure points.

---

## FILE: `sources/base-system/shadow/tests/failures/chage/06_chage_rename_passwd_failure/config.txt`

### Purpose
Defines fixture input for this test scenario’s account/group baseline.

### Important symbols / configuration
- `group foo, GID 1000`: minimal group declaration used by harness config generation.

### Dependencies
- Consumed indirectly by common config machinery (`change_config` flow), not by this script directly.

### Integration role
Provides deterministic fixture state so post-run file comparisons are meaningful.

### Risks / fragility
- Minimal fixture may hide interactions that only appear with richer passwd/group layouts.
- Hardcoded numeric GID could conflict in less-isolated environments if harness isolation is weak.

### Study notes
- Treat as declarative test fixture metadata; behavioral logic lives in harness + `chage.test`.

