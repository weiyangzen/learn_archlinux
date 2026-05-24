# Research: sources/base-system/shadow/tests/failures/grpunconv/04_grpunconv_unlink_gshadow_failure/grpunconv.test

Source group: `group-005368-9404331cb717`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/grpunconv/04_grpunconv_unlink_gshadow_failure/config.txt`

- **Purpose**: Minimal test fixture defining one group entry used by the failure scenario for `grpunconv`.
- **Important symbols/configuration**:
  - `group foo, GID 1000`: declares expected group identity in test setup.
- **Dependencies**:
  - Consumed by test harness helpers (likely via `change_config` from shared scripts) to materialize `/etc/group`-related state.
- **Integration role**:
  - Provides deterministic input so the test can focus on unlink failure behavior, not group parsing complexity.
- **Risks / edge considerations**:
  - Very sparse fixture; does not exercise multi-group or unusual GID/name edge cases.
- **Study notes**:
  - Treat as baseline data seed, not behavior logic. Real assertions are driven in `grpunconv.test`.

---

### `sources/base-system/shadow/tests/failures/grpunconv/04_grpunconv_unlink_gshadow_failure/grpunconv.test`

- **Purpose**: Verifies `grpunconv` reports failure and preserves account files when `/etc/gshadow` cannot be removed.
- **Important symbols/configuration**:
  - `set -e`: fail fast for unexpected command errors.
  - `log_start`, `log_status`, `save_config`, `restore_config`, `change_config`: shared harness lifecycle hooks.
  - `trap '... restore_config' 0`: ensures environment rollback on exit/failure.
  - Fault injection:
    - `LD_PRELOAD=../../../common/unlink_failure.so`
    - `FAILURE_PATH=/etc/gshadow`
    - Runs `grpunconv` with stderr captured to `tmp/grpunconv.err`.
  - Exit expectation: `status` must equal `3`.
  - Output expectation: `diff -au data/grpunconv.err tmp/grpunconv.err`.
  - File integrity checks via `../../../common/compare_file.pl` against:
    - `/etc/passwd` vs `config/etc/passwd`
    - `/etc/group` vs `data/group`
    - `/etc/shadow` vs `config/etc/shadow`
    - `/etc/gshadow` vs `config/etc/gshadow`
- **Dependencies**:
  - Shared test libs: `../../../common/config.sh`, `../../../common/log.sh`.
  - Injected shared object: `unlink_failure.so`.
  - Comparator utility: `compare_file.pl`.
  - Fixture/expected files under `config/` and `data/`.
- **Integration role**:
  - Negative-path regression test in `shadow` suite; validates robust error handling and non-destructive behavior when file unlink fails.
- **Risks / edge considerations**:
  - Asserts exact stderr via `diff`; may be brittle to wording/format localization changes.
  - Hard-coded expected status `3`; behavior changes in upstream `grpunconv` could break test semantics.
  - Relies on LD_PRELOAD mechanics; environment/toolchain differences could affect failure injection reliability.
- **Study notes**:
  - Core contract captured here: on unlink failure, `grpunconv` must fail with specific code, emit diagnostic, and leave auth/group files unchanged.
  - Good candidate to cross-read with sibling failure tests to map full exit-code taxonomy and error-message conventions.

