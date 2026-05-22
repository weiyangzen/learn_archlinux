# Research: sources/base-system/btrfs-progs/tests/misc-tests/005-convert-progress-thread-crash/test.sh

## Purpose
This shell test stress-checks `btrfs-convert` against an ext4-formatted test device in repeated cycles to expose a historical crash scenario related to convert progress/thread behavior. It runs conversion 20 times to increase the chance of catching intermittent thread/conflict failures.

## Important Symbols / Config
- `source "$TEST_TOP/common"`: imports the btrfs-progs test harness utilities and environment.
- `check_prereq btrfs-convert`: skips/fails early if required tool is unavailable.
- `mkfs.ext4 -V`: used as a feature/existence probe for ext4 tooling.
- `prepare_test_dev`: harness helper that provisions `TEST_DEV` for destructive test operations.
- `TEST_DEV`: target block device under test.
- `RESULTS`: log file receiving `mkfs.ext4` output (`&>>`).
- `_not_run`: harness path for dependency/setup-based skip handling.
- `_log`: emits loop progress markers.
- `run_check "$TOP/btrfs-convert" "$TEST_DEV"`: executes conversion command with harness checking semantics.

## Dependencies
- Runtime tools: `bash`, `mkfs.ext4` (from e2fsprogs), `btrfs-convert`.
- Harness environment from `tests/common` (via `$TEST_TOP/common`), including helper functions and variables (`check_prereq`, `prepare_test_dev`, `run_check`, `_not_run`, `_log`, `TEST_DEV`, `RESULTS`, `TOP`).

## Integration Role
- Located under `tests/misc-tests`, this is a targeted regression/stability test.
- Integrates into the broader btrfs-progs test runner through shared harness conventions rather than standalone execution.
- Focuses on conversion path reliability from ext4 to btrfs, complementing functional convert coverage with repetition-based stress.

## Risks / Weaknesses
- Non-deterministic bug triggering: 20 iterations may still miss rare races.
- Device-level destructive actions: depends on correct `prepare_test_dev` isolation.
- Environment sensitivity: behavior may vary with kernel, block stack timing, and host load.
- Skip-heavy outcomes if prerequisites are absent can mask coverage gaps in lightweight CI environments.

## Study Notes
- The test intentionally recreates identical preconditions each loop (`mkfs.ext4 -F` then convert), minimizing state carryover noise.
- Failure semantics are delegated to harness wrappers (`run_check` and `_not_run`), so understanding `tests/common` is essential for exact pass/fail/skip behavior.
- Header comment says `convert-thread-conflict`; directory name references `convert-progress-thread-crash`, indicating historical naming drift but same thematic bug class (thread-related convert instability).
- Source metadata: 351 bytes, ASCII executable shell script.
