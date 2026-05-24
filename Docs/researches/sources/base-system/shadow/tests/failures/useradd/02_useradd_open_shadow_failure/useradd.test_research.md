# Research: sources/base-system/shadow/tests/failures/useradd/02_useradd_open_shadow_failure/useradd.test

Source group: `group-005466-a9e3a45341a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/useradd/02_useradd_open_shadow_failure/config.txt`

- **Purpose**: Defines minimal account database seed input for this failure test case.
- **Important symbols/configuration**:
  - `group foo, GID 1000`: pre-creates a group entry (`foo`) so `useradd foo` runs in a controlled state.
- **Dependencies**:
  - Consumed by the test harness helpers (`save_config` / `change_config`) from shared scripts.
- **Integration role**:
  - Provides deterministic `/etc/group` baseline before fault injection against `/etc/shadow`.
- **Risks**:
  - If GID `1000` or group `foo` conflicts with environment assumptions, test isolation may degrade.
  - Very sparse config means behavior depends heavily on shared harness defaults.
- **Study notes**:
  - This file is intentionally tiny; most scenario setup is delegated to common framework scripts.

### `sources/base-system/shadow/tests/failures/useradd/02_useradd_open_shadow_failure/useradd.test`

- **Purpose**: Verifies `useradd` fails cleanly when `/etc/shadow` cannot be opened for read/write.
- **Important symbols/configuration**:
  - `set -e`: aborts on unexpected command failures.
  - `LD_PRELOAD=.../open_RDWR_failure.so` + `FAILURE_PATH=/etc/shadow`: injects targeted open(2) failure.
  - Exit status check: expects `status == 1`.
  - Error text check: `diff -au data/useradd.err tmp/useradd.err`.
  - State integrity checks: compares `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against saved config using `compare_file.pl`.
  - Safety/cleanup:
    - `save_config`, `restore_config`
    - `trap 'log_status ... "FAILURE"; restore_config' 0` then cleared on success.
- **Dependencies**:
  - Shared harness: `../../../common/config.sh`, `../../../common/log.sh`
  - Fault injector: `../../../common/open_RDWR_failure.so`
  - Comparator: `../../../common/compare_file.pl`
  - Golden stderr fixture: `data/useradd.err`
- **Integration role**:
  - Negative-path regression test in shadow’s `useradd` failure suite; ensures no partial account DB mutations when shadow file access fails.
- **Risks**:
  - Relies on exact stderr matching; message wording/localization changes can cause brittle failures.
  - Depends on `LD_PRELOAD` behavior and dynamic linker support; may be fragile across constrained runtimes.
  - Uses real `/etc/*` paths under harness control, so isolation correctness is critical.
- **Study notes**:
  - Core assertion pattern is: inject syscall failure -> confirm exit code -> confirm user-facing error -> confirm all auth DB files unchanged.
  - Good reference test for transactional behavior expectations around account creation failures.

