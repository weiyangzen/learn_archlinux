# Research: sources/base-system/shadow/tests/failures/pwunconv/04_pwunconv_unlink_shadow_failure/pwunconv.test

Source group: `group-005459-b75d8ea5a2d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/pwunconv/04_pwunconv_unlink_shadow_failure/config.txt`

**Purpose**
- Test fixture input defining a minimal group database entry for this scenario.

**Important symbols/configuration**
- `group foo, GID 1000`: establishes expected `/etc/group` content used by the test harness.

**Dependencies**
- Consumed indirectly by shared test setup (`change_config`/`restore_config`) in common test scripts.

**Integration role**
- Provides deterministic group state so post-run comparisons against `/etc/group` are stable.

**Risks**
- Very minimal fixture; if broader group assumptions are added elsewhere, this may become insufficient.

**Study notes**
- This file is not executable logic; it is baseline state data for the failure test.

---

## FILE: `sources/base-system/shadow/tests/failures/pwunconv/04_pwunconv_unlink_shadow_failure/pwunconv.test`

**Purpose**
- Verifies `pwunconv` failure handling when `/etc/shadow` cannot be unlinked.
- Confirms correct exit status and error message, and checks no unintended file mutations.

**Important symbols/configuration**
- `set -e`: abort on unexpected command failures.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: guarantees rollback/reporting on exit unless cleared.
- `LD_PRELOAD=../../../common/unlink_failure.so FAILURE_PATH=/etc/shadow pwunconv`: injects unlink failure for `/etc/shadow`.
- Expected exit code: `status == 3`.
- Error output check: `diff -au data/pwunconv.err tmp/pwunconv.err`.
- State validation: `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Shared helpers: `../../../common/config.sh`, `../../../common/log.sh`.
- Fault injection library: `../../../common/unlink_failure.so`.
- Comparator utility: `../../../common/compare_file.pl`.
- Fixture/reference files under `config/` and `data/`.

**Integration role**
- Part of the `shadow` project failure-mode regression suite.
- Exercises robustness/atomicity expectations around `pwunconv` system-file operations.

**Risks**
- Hard-coded expected exit code/message can break with intentional upstream behavior/message changes.
- Depends on `LD_PRELOAD` behavior and environment support.
- Uses fixed temp path `tmp/pwunconv.err`; parallel runs could conflict if isolation is not guaranteed.

**Study notes**
- Test asserts both signaling (`exit 3`, stderr text) and non-destructive behavior (all account files unchanged), which is strong for failure-path coverage.

