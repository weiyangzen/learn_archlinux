# Research: sources/base-system/shadow/tests/failures/groupdel/01_groupdel_gshadow_rename_failure/groupdel.test

Source group: `group-005272-439a7f3d8bbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/groupdel/01_groupdel_gshadow_rename_failure/config.txt`

### Purpose
Defines the initial fixture state for the test scenario: a single group entry (`foo`, GID `1000`) that will be targeted by `groupdel`.

### Important symbols / configuration
- `group foo, GID 1000`
  - Minimal group dataset needed so `groupdel foo` has a concrete deletion target.

### Dependencies
- Consumed by shared test harness helpers (via `save_config` / `change_config` flow in the test script), not directly executed.

### Integration role
- Provides deterministic input state for the failure-injection test so output/status assertions are meaningful.

### Risks
- Very sparse fixture; if harness assumptions require additional groups/users, behavior may depend on external baseline files.
- If parser format expectations in harness change, this single-line format could break setup.

### Study notes
- Useful to trace where this config is transformed into `/etc/group` and related files during `change_config`.

---

## FILE: `sources/base-system/shadow/tests/failures/groupdel/01_groupdel_gshadow_rename_failure/groupdel.test`

### Purpose
Validates that `groupdel` correctly reports and handles failure when saving a new `/etc/gshadow` file (rename failure path), including exit code, stderr content, and filesystem rollback/integrity.

### Important symbols / configuration
- `set -e`: fail fast on unexpected command failures.
- `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared harness behavior (config staging, logging, restore).
- `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on early exit.
- Failure injection:
  - `LD_PRELOAD=../../../common/rename_failure.so`
  - `FAILURE_PATH=/etc/gshadow`
  - Forces rename failure specifically for `/etc/gshadow`.
- Assertions:
  - Exit status must be `10`.
  - `tmp/groupdel.err` must match `data/groupdel.err`.
  - File integrity checks via `compare_file.pl`:
    - `/etc/passwd` unchanged vs `config/etc/passwd`
    - `/etc/group` expected vs `data/group`
    - `/etc/shadow` unchanged vs `config/etc/shadow`
    - `/etc/gshadow` unchanged vs `config/etc/gshadow`

### Dependencies
- Shell environment and `groupdel` binary.
- Shared test utilities/scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
  - `../../../common/rename_failure.so`
- Fixture files under `config/`, `data/`, and writable `tmp/`.

### Integration role
- Part of Shadow’s failure-path regression suite for `groupdel`.
- Confirms transactional/partial-update behavior around auth database files when one write path fails.

### Risks
- Hard-coded expected status `10` may be brittle across platform or upstream behavior changes.
- `LD_PRELOAD`-based fault injection can be sensitive to loader/security settings.
- `set -e` + grouped `&& exit 1 || { status=$?; }` logic is subtle; maintenance mistakes can invert expected flow.
- Relies on exact stderr diff; small wording/localization changes can fail test without behavioral regression.

### Study notes
- This test expects `/etc/group` to match `data/group` even when `/etc/gshadow` save fails, indicating intended partial state handling for this failure mode.
- Compare with sibling failure tests to map consistency guarantees across `/etc/group`, `/etc/gshadow`, and other database update paths.

