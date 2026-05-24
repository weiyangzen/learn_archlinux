# Research: sources/base-system/shadow/tests/failures/pwconv/04_pwconv_rename_shadow_failure/pwconv.test

Source group: `group-005444-bafbd17e1f3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/pwconv/04_pwconv_rename_shadow_failure/config.txt`
- **Purpose**: Minimal fixture input for the test case; defines one group entry used when test harness rebuilds `/etc/group`.
- **Important symbols/configuration**: `group foo, GID 1000` establishes deterministic group state for comparison checks later.
- **Dependencies**: Consumed indirectly by shared test helpers (`save_config`/`change_config`) and by final file comparisons in `pwconv.test`.
- **Integration role**: Keeps filesystem/account DB baseline small so failure behavior is isolated to `pwconv` shadow-file write path.
- **Risks**: Sparse fixture may miss interactions with richer real-world group databases; test validates failure handling, not broad data-compatibility.
- **Study notes**: This file is not executable logic; value is in reproducible baseline data for negative-path testing.

### `sources/base-system/shadow/tests/failures/pwconv/04_pwconv_rename_shadow_failure/pwconv.test`
- **Purpose**: Negative test verifying `pwconv` behavior when shadow-file rename/write fails; ensures error reporting and non-destructive system file state.
- **Important symbols/configuration**:
  - `set -e` for strict shell failure behavior.
  - `log_start`/`log_status` plus trap-based cleanup for harness reporting.
  - `LD_PRELOAD=../../../common/rename_failure.so` and `FAILURE_PATH=/etc/shadow` to inject rename failure.
  - Expected exit status: `3`.
  - Golden stderr check: `diff -au data/pwconv.err tmp/pwconv.err`.
- **Dependencies**:
  - Shared harness scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Fault injector library: `rename_failure.so`.
  - External tools: `pwconv`, `diff`, Perl comparator `../../../common/compare_file.pl`.
  - Test data files under `config/etc/*` and `data/pwconv.err`.
- **Integration role**: Part of `shadow` failure-suite coverage; asserts transactional safety when `pwconv` cannot create/rename `/etc/shadow`:
  - `/etc/passwd`, `/etc/group`, `/etc/gshadow` unchanged.
  - `/etc/shadow` remains absent after induced failure.
- **Risks**:
  - Highly environment-coupled (`/etc/*` mutation, preload behavior, expected localized stderr text).
  - Exit code and message format assumptions can break across platform/build variants.
  - If trap/cleanup fails, host test environment may be left modified.
- **Study notes**:
  - The `&& exit 1 || { status=$?; }` pattern explicitly captures failing `pwconv` status while still treating unexpected success as test failure.
  - Core invariant tested is “fail loudly, do not partially commit account database changes.”

