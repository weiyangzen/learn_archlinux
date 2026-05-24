# Research: sources/base-system/shadow/tests/failures/useradd/12_useradd_open_subuid_failure/useradd.test

Source group: `group-005507-5c2486835a10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/useradd/12_useradd_open_subuid_failure/config.txt`

- **Purpose**: Minimal fixture input defining a pre-existing group (`foo`, GID `1000`) for this failure test scenario.
- **Important symbols/configuration**:
  - `group foo, GID 1000`: establishes baseline `/etc/group` state before running `useradd`.
- **Dependencies**:
  - Consumed by shared test harness helpers (`save_config` / `change_config`) from the surrounding Shadow test framework.
- **Integration role**:
  - Provides deterministic initial account database state so the failure being tested is specifically about `/etc/subuid` open failure, not missing baseline entities.
- **Risks**:
  - If fixture parsing rules change in harness scripts, this line could be ignored or misapplied, weakening test determinism.
- **Study notes**:
  - This file is intentionally tiny; most behavior is driven by `useradd.test` and preload fault injection.

---

### FILE: `sources/base-system/shadow/tests/failures/useradd/12_useradd_open_subuid_failure/useradd.test`

- **Purpose**: Verifies `useradd` correctly fails and reports an error when it cannot open `/etc/subuid`.
- **Important symbols/configuration**:
  - `set -e`: fail-fast script behavior.
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so` + `FAILURE_PATH=/etc/subuid`: fault injection hook to force open/read-write failure on target path.
  - Expected exit code: `16` (`test "$status" = "16"`).
  - Error output check: `diff -au data/useradd.err tmp/useradd.err`.
  - Cleanup/rollback safety:
    - `save_config`, `restore_config`, `change_config`
    - `trap 'log_status ... "FAILURE"; restore_config' 0`
- **Dependencies**:
  - Shell helpers: `../../../common/config.sh`, `../../../common/log.sh`.
  - Shared tools: `compare_file.pl`, preload library `open_RDWR_failure.so`.
  - Test data artifacts: `data/useradd.err`, `config/etc/*` snapshots.
  - System binaries/files under test: `useradd`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.
- **Integration role**:
  - Belongs to Shadow’s negative/failure test suite for `useradd`.
  - Ensures transactional behavior: on `/etc/subuid` failure, no account database files are modified.
- **Risks**:
  - Exit code `16` is hardcoded; upstream semantic changes could break test without functional regression.
  - Error message diff is exact-text based, so localization/wording changes can cause brittle failures.
  - Relies on `LD_PRELOAD`; environments restricting preload or differing loader behavior may invalidate test.
- **Study notes**:
  - Test pattern is classic: inject fault, assert non-zero status + exact stderr + full file immutability.
  - Useful template for adding similar tests around `/etc/subgid`, lock files, or permission-denied paths.

