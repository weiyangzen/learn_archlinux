# Research: sources/base-system/shadow/tests/failures/useradd/01_useradd_open_passwd_failure/useradd.test

Source group: `group-005462-7974fc9904b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/useradd/01_useradd_open_passwd_failure/config.txt`

### Purpose
Defines minimal test fixture input for account database state before running the failure test.

### Important symbols / configuration
- `group foo, GID 1000`
  - Pre-seeds a group entry (`foo`) with fixed GID `1000`.
  - Likely consumed by shared test setup (`change_config`) to materialize `/etc/group` test content.

### Dependencies
- Indirectly depends on the test harness parser/loader for `config.txt` format (not shown here).
- Used together with generated `config/etc/*` baseline files compared later in the test.

### Integration role
- Provides deterministic initial group state so `useradd foo` behavior is tested under controlled conditions.
- Ensures post-failure file comparisons are meaningful.

### Risks
- If parser semantics change, this terse line may no longer produce expected fixture state.
- Hardcoded GID can conflict with other fixture assumptions if reused across tests.

### Study notes
- This file is intentionally minimal; the main value is reproducibility, not broad coverage of account state variants.

---

## `sources/base-system/shadow/tests/failures/useradd/01_useradd_open_passwd_failure/useradd.test`

### Purpose
Validates that `useradd`:
1. fails when `/etc/passwd` cannot be opened for read/write,  
2. returns exit status `1`,  
3. emits expected error text, and  
4. leaves account files unchanged.

### Important symbols / configuration
- `set -e`: fail-fast for unexpected command errors.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared harness for config staging and logging.
- `save_config`, `change_config`, `restore_config`: lifecycle for temporary system-file test state.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup + failure logging on any premature exit.
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/passwd`
  - Forces open(…RDWR…) failure on `/etc/passwd`.
- Error capture: `useradd foo 2>tmp/useradd.err`.
- Assertions:
  - `test "$status" = "1"`
  - `diff -au data/useradd.err tmp/useradd.err`
  - `compare_file.pl` checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

### Dependencies
- Shared test harness scripts and logger in `tests/common/`.
- Preload library `open_RDWR_failure.so` for deterministic syscall failure simulation.
- Golden error output file `data/useradd.err`.
- Perl comparator `compare_file.pl`.
- Availability of `useradd` binary and writable test environment for `/etc/*` virtualization by harness.

### Integration role
- Part of the `shadow` failure-path regression suite for `useradd`.
- Guards error handling and transactional integrity (no partial file mutations on failure).

### Risks
- Tight coupling to exact stderr text (`diff` against golden file) can cause brittle failures on wording/localization changes.
- Requires dynamic loader behavior (`LD_PRELOAD`); may be unreliable in restricted/static environments.
- Assumes exit code contract (`1`) stays stable across versions.
- Uses trap on signal `0` (EXIT); if harness cleanup changes, false positives/negatives are possible.

### Study notes
- The script uses `&& exit 1 || { status=$?; }` to ensure success of `useradd` is treated as test failure while still capturing nonzero status.
- Strong emphasis on post-failure file immutability across all four account databases, not only `/etc/passwd`.

