# Research: sources/base-system/btrfs-progs/tests/convert-tests/010-reiserfs-basic/test.sh

## Purpose
This test script validates `btrfs-convert` behavior when converting a ReiserFS filesystem into Btrfs across a small matrix of Btrfs feature modes and target nodesizes. It is part of the `convert-tests` suite and focuses on baseline ReiserFS conversion coverage.

## Important Symbols / Config
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports shared test framework functions and conversion helpers.
- `check_kernel_support_reiserfs`: gates execution on kernel ReiserFS support; skips with `_not_run` if unavailable.
- `check_prereq btrfs-convert`: requires conversion tool presence.
- `check_global_prereq mkreiserfs`: requires ReiserFS mkfs utility.
- `setup_root_helper`, `prepare_test_dev`: prepares privileged execution and a disposable test block device.
- Feature loop: `for feature in '' 'block-group-tree'; do ... done`
  - Runs the same conversion scenario for default features and `block-group-tree` mode.
- `convert_test reiserfs "$feature" ... <nodesize> mkreiserfs -b 4096`:
  - Executes conversion cases labeled as `reiserfs 4k/16k/64k nodesize`.
  - Uses ReiserFS creation command `mkreiserfs -b 4096` for source FS setup.

## Dependencies
- Local harness files provided by `btrfs-progs` test infrastructure:
  - `common`
  - `common.convert`
- Runtime tools:
  - `btrfs-convert`
  - `mkreiserfs`
- Kernel capability:
  - ReiserFS support enabled.
- Privilege/environment helpers in the harness for device setup.

## Integration Role
- Sits in `tests/convert-tests/010-reiserfs-basic`, indicating an early/basic conversion regression target.
- Integrates with shared conversion test functions so results flow into the common suite reporting and skip/fail conventions.
- Adds filesystem-specific coverage (ReiserFS source) while reusing generic conversion orchestration.

## Risks / Gaps
- Coverage is narrow to one ReiserFS block size (`-b 4096`) and only two feature configurations.
- Script correctness depends heavily on helper implementations (`convert_test`, device prep, skip logic), which are external to this file.
- ReiserFS support is often absent in modern kernels/distributions, so this case may frequently skip and provide limited CI signal.
- The description strings mention nodesize variants while source FS block size remains fixed; misunderstanding this distinction could lead to incorrect test assumptions.

## Study Notes
- The script is intentionally small and matrix-driven: one source format, two feature modes, three target nodesizes.
- The key behavioral contract here is not custom shell logic, but correct parameterization of `convert_test` with ReiserFS setup tooling.
- For deeper analysis, inspect `common.convert` to confirm how `nodesize` and feature flags are applied to `btrfs-convert` and how post-conversion validation is performed.
